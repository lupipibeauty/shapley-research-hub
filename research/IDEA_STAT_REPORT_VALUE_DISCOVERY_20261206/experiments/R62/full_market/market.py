"""A single buyer in the author's simulator, with a local model and a research trace."""
import argparse
import json
import math
import re
from pathlib import Path

import compat
from model import LocalModel, load


def inputs(folder, config, data):
    # The author's builder prices a paper as citations / (works + 1).
    dataset = {}
    for seller in data["vendors"]:
        author = dict(id=seller["id"], display_name=seller["id"], orcid="",
                      works_count=1, cited_by_count=2 * seller["price"])
        if seller["id"] not in config["seller_ids"]:
            continue
        for key, title, text, _ in seller["blocks"]:
            block = dict(document_id=key, document_title=title, section_title="Results",
                         publication_date="2026", token_start=0, token_end=len(text.split()),
                         content=text)
            dataset[key] = dict(blocks=[block], metadata=dict(authorships=[
                dict(author_position="first", author=author, institutions=[dict(
                    id="inst-"+seller["id"], display_name="Institute "+seller["id"],
                    ror="", country_code="CN", type="research")])]))
    question = dict(buyer_name="buyer", question=config["question"], question_type="specific",
                    gold_block_id=None, gold_block=next(iter(dataset.values()))["blocks"][0])
    compat.dump_dict(dataset, folder / "dataset.json")
    compat.dump_dict([question], folder / "questions.json")
    return dict(
        rng_seed=config["seed"], llm_name=config["model"], run_type="retrieve",
        dataset_path=str(folder / "dataset.json"), questions_path=str(folder / "questions.json"),
        question_type="specific", query_range="0", fraction_active_vendors=1.0,
        buyer_max_budget_mean=math.log(config["budget"]), buyer_max_budget_sigma=0,
        buyer_urgency_min=config["deadline"], buyer_urgency_max=config["deadline"]+1,
        query_creation_time_start=0, query_creation_time_end=1,
        author_fraction_of_private_blocks=0, author_response_time_mean=0, author_response_time_sigma=0,
        buyer_agent_kwargs=dict(quote_review_top_k=len(config["seller_ids"]),
                               num_quote_gathering_steps=2, use_reranker=False,
                               max_query_depth=config["max_query_depth"],
                               max_num_follow_up_questions_per_question=1),
        vendor_agent_kwargs=dict(retriever_config=dict(
            filter_with_mips=False, use_query_keywords=False, bm25_top_k=1)),
        **{"runner/duration": config["deadline"]+2})


def offer_record(quote):
    block = quote.answer_blocks[0]
    return dict(id=block.document_id, seller=quote.issued_by.principal.name,
                price=quote.price, score=float(quote.relevance_scores[0]),
                body=block.content, metadata=block.metadata)


class Market:
    def __init__(self, folder, config, data, log):
        self.folder = folder
        self.config = config
        self.settings = inputs(folder, config, data)
        self.log = log
        self.model = LocalModel(config, log)
        self.rounds = []

    def observe(self, market):
        self.market = market
        buyer, = market.buyer_agents
        self.buyer = buyer
        if len(market.vendor_agents) < 2:
            raise ValueError("Expected multiple sellers")
        # Normalize the lognormal builder's floating-point roundoff before activation.
        if not math.isclose(buyer.principal.budget, self.config["budget"]):
            raise ValueError("Unexpected initial budget")
        buyer.principal.query.max_budget = self.config["budget"]
        self.log("market_open", budget=buyer.principal.budget, buyer=buyer.principal.name,
                 sellers=[s.principal.name for s in market.vendor_agents],
                 pre_purchase="body", post_purchase="purchased_only")
        post = market.bulletin_board.post
        receive = buyer.receive_quote
        accept = buyer.accept_or_claim_quote
        reject = buyer.reject_quote

        def publish(query):
            # Vendors use created_at_time as the visibility cursor. A queued follow-up
            # becomes visible at publication, not at its earlier creation step.
            query.created_at_time = market.now
            query.urgency = query.required_by_time - market.now
            post(query)
            self.log("publish", time=market.now, question=query.text, budget=query.max_budget,
                     deadline=query.required_by_time)

        def quote_received(quote):
            receive(quote)
            self.log("quote", time=market.now, question=quote.query.text, **offer_record(quote))

        def payment(quote):
            before = buyer.credit
            seller = quote.issued_by
            seller_before = seller.credit
            accept(quote)
            self.log("settle", time=market.now, question=quote.query.text,
                     id=quote.answer_blocks[0].document_id, seller=seller.principal.name,
                     status=quote.quote_status.name, amount=before-buyer.credit,
                     buyer_before=before, buyer_after=buyer.credit,
                     seller_before=seller_before, seller_after=seller.credit)

        def rejected(quote):
            reject(quote)
            self.log("reject", time=market.now, question=quote.query.text,
                     id=quote.answer_blocks[0].document_id)

        market.bulletin_board.post = publish
        buyer.receive_quote = quote_received
        buyer.accept_or_claim_quote = payment
        buyer.reject_quote = rejected

    def choose(self, quotes, budget, **kwargs):
        if not quotes:
            return []
        question = quotes[0].query.text
        offers = [offer_record(q) for q in quotes]
        visible = [dict(price=o["price"], visible=o["body"]) for o in offers]
        self.log("inspection", time=self.market.now, question=question,
                 permission="body", offers=visible, budget=budget)
        indices = self.model.choose(question, visible, budget)
        selected = [quotes[i-1] for i in indices]
        row = dict(question=question, budget=budget, offers=offers,
                   bought=[o.answer_blocks[0].document_id for o in selected])
        self.rounds.append(row)
        self.log("choice", time=self.market.now, **row)
        return selected

    def answer(self, query, quotes, **kwargs):
        evidence = [q.answer_blocks[0].content for q in quotes]
        self.log("evidence", question=query.text, ids=[q.answer_blocks[0].document_id for q in quotes])
        prompt = (f"{query.text} Use only this evidence: " + " ".join(evidence)
                  + " Answer in one sentence. If missing, say Unknown.")
        answer = self.model.call("answer", prompt)
        # Synthetic task: check the provenance of each numeric claim, not its truth.
        values = set(re.findall(r"\d+(?:\.\d+)?", " ".join(evidence)))
        if not set(re.findall(r"\d+(?:\.\d+)?", answer)) <= values:
            self.log("unsupported_number", question=query.text, output=answer)
            return "Unknown"
        return answer

    def follow_up(self, question, current_answer, **kwargs):
        prompt = (f"Goal: {self.config['goal']} Current answer: {current_answer} "
                  "Ask one short question about the missing month.")
        response = self.model.call("follow_up", prompt)
        if not response.endswith("?") or response == question:
            self.log("invalid_follow_up", output=response)
            return []
        return [response]

    def refine(self, question, original_answer, follow_up_questions,
               answers_to_follow_up_questions, **kwargs):
        evidence = " ".join([original_answer, *answers_to_follow_up_questions])
        return self.model.call("refine", f"{self.config['goal']} Evidence: {evidence} "
                               "Give both rates and the change in one sentence.")

    def finish(self):
        buyer = self.buyer
        answer = buyer.principal.answer
        balances = {s.principal.name: s.credit for s in self.market.vendor_agents}
        self.log("market_close", time=self.market.now, buyer_balance=buyer.credit,
                 seller_balances=balances, answer=answer.text if answer else None)
        compat.dump_dict(self.rounds, self.folder / "rounds.json")
        if not self.market.all_buyer_agents_terminated or buyer.credit < 0 or (
                buyer.credit + sum(balances.values()) != self.config["budget"]):
            raise ValueError("Invalid market close")
        if len(self.rounds) < 2 or not all(row["bought"] for row in self.rounds[:2]):
            raise RuntimeError("Two purchase rounds were not completed")
        if not answer or not answer.success:
            raise RuntimeError("No final answer")


def run(source, folder, config_path="config.json"):
    config = load(config_path)
    data = load(config["data"])
    folder = folder.resolve()
    folder.mkdir(parents=True)
    compat.dump_dict(config, folder / "config.json")
    compat.dump_dict(data, folder / "market.json")
    with (folder / "events.jsonl").open("x", encoding="utf8") as trace:
        def log(event, **args):
            print(json.dumps(dict(event=event, **args), default=compat.number), file=trace, flush=True)
        market = Market(folder, config, data, log)
        try:
            compat.install(source.resolve(), config, market)
            market.finish()
        except Exception as exc:
            log("error", reason=str(exc))
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--config", default="config.json")
    args = parser.parse_args()
    run(args.source, args.folder, args.config)
