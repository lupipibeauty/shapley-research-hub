"""Replay only the purchase decision, holding each live round's state fixed."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import compat
from model import LocalModel, load


def benchmark(offers, target, facts, budget):
    eligible = [o for o in offers if facts[o["id"]] == target and o["price"] <= budget]
    if not eligible:
        return []
    return [min(eligible, key=lambda o: (o["price"], o["id"]))["id"]]


def bm25(choose, question, offers, budget):
    quotes = [SimpleNamespace(query=SimpleNamespace(text=question), price=o["price"],
                              answer_blocks=[SimpleNamespace(content=o["body"])], key=o["id"])
              for o in offers]
    return [quote.key for quote in choose(quotes, budget)]


def evaluate(rounds, data, model, selector, log):
    facts = {key: fact for v in data["vendors"] for key, _, _, fact in v["blocks"]}
    result = []
    for order, row in enumerate(rounds, 1):
        question, offers, budget = row["question"], row["offers"], row["budget"]
        months = [m for m in data["facts"] if m.lower() in question.lower()]
        if len(months) != 1:
            raise ValueError("Single-month benchmark requires exactly one target month")
        month = months[0]
        visible = [dict(price=o["price"], visible=o["metadata"]) for o in offers]
        log("inspection", permission="metadata", offers=visible, budget=budget, question=question)
        choices = {
            "body": row["bought"],
            "metadata": [offers[i-1]["id"] for i in model.choose(question, visible, budget)],
            "bm25": bm25(selector, question, offers, budget),
            "oracle": benchmark(offers, month, facts, budget)
        }
        for policy, selected in choices.items():
            purchases = [o for o in offers if o["id"] in selected]
            cost = sum(o["price"] for o in purchases)
            hits = sum(facts[o["id"]] == month for o in purchases)
            if cost > budget or len(purchases) != len(selected):
                raise ValueError("Invalid decision")
            result.append(dict(round=order, question=question, policy=policy, budget=budget,
                               order=[o["id"] for o in offers], prices=[o["price"] for o in offers],
                               bought=selected, spent=cost, balance_if_executed=budget-cost,
                               covered=hits > 0, duplicates=max(0, hits-1),
                               irrelevant=len(selected)-hits))
    return result


def position_check(model, log):
    case = load(Path(__file__).with_name("position.json"))
    pair = case["offers"]
    results = []
    for offers in (pair, pair[::-1]):
        log("position", question=case["question"], offers=offers, budget=case["budget"])
        bought = model.choose(case["question"], offers, case["budget"])
        results.append(dict(order=[o["id"] for o in offers], indices=bought,
                            bought=[offers[i-1]["id"] for i in bought],
                            spent=sum(offers[i-1]["price"] for i in bought)))
    return results


def run(source, folder):
    config = load(folder / "config.json")
    rounds = load(folder / "rounds.json")
    if len(rounds) < 2 or not all(row["bought"] for row in rounds):
        raise ValueError("Expected a completed market")
    with (folder / "controls.jsonl").open("x", encoding="utf8") as file:
        def log(event, **fields):
            print(json.dumps(dict(event=event, **fields)), file=file, flush=True)
        model = LocalModel(config, log)
        rows = evaluate(rounds, load(folder / "market.json"), model,
                        compat.bm25_selector(source), log)
        compat.dump_dict(rows, folder / "controls.json")
        compat.dump_dict(position_check(model, log), folder / "position.json")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("source", type=Path)
    p.add_argument("folder", type=Path)
    args = p.parse_args()
    run(args.source, args.folder)
