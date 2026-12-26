"""Verify payments, evidence and the matched controls without calling a model."""
import json
import re
import sys
from pathlib import Path

from model import load
from delivery import facts_from_receipts


def events(path):
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


def audit(folder):
    config = load(folder / "config.json")
    rows = events(folder / "events.jsonl")
    def by_type(kind):
        return [r for r in rows if r["event"] == kind]

    opening, = by_type("market_open")
    closing, = by_type("market_close")
    money = opening["budget"]
    sellers = dict.fromkeys(opening["sellers"], 0)
    assert money == config["budget"] and len(sellers) >= 2
    seen = {}
    purchases = {}
    for row in rows:
        kind = row["event"]
        if kind == "publish":
            assert row["budget"] == money
        if kind == "quote":
            seen[row["question"], row["id"]] = row
        if kind == "settle":
            key = (row["question"], row["id"])
            quote = seen[key]
            seller = row["seller"]
            assert key not in purchases and quote["seller"] == seller
            assert row["amount"] == quote["price"] > 0
            assert (money, sellers[seller]) == (row["buyer_before"], row["seller_before"])
            money -= row["amount"]
            sellers[seller] += row["amount"]
            assert money >= 0 and (money, sellers[seller]) == (row["buyer_after"], row["seller_after"])
            purchases[key] = quote["body"]
        if kind == "evidence":
            assert set(row["ids"]) == {k for q, k in purchases if q == row["question"]}
    assert money == closing["buyer_balance"] and sellers == closing["seller_balances"]
    assert money + sum(sellers.values()) == config["budget"]
    summary = load(folder / "bazaar_summary.json")
    buyer, = summary["buyer_agents"]
    assert buyer["principal"]["answer"]["text"] == closing["answer"]
    assert len(buyer["accepted_quotes"]) == len(purchases)
    rounds = load(folder / "rounds.json")
    assert len(rounds) == 2 and all(r["bought"] for r in rounds)
    assert not by_type("error")
    follow_up, = [r for r in by_type("model_output") if r["stage"] == "follow_up"]
    assert follow_up["output"] == rounds[1]["question"] == by_type("publish")[1]["question"]
    graph = buyer["query_manager"]
    assert graph["adjacency_matrix"] == [[0, 1], [0, 0]]
    assert len(by_type("evidence")) == 2
    answer_calls = [r for r in by_type("model_input") if r["stage"] == "answer"]
    for row, call in zip(rounds, answer_calls, strict=True):
        prompt = call["request"]["messages"][1]["content"]
        assert [o["id"] for o in row["offers"] if o["body"] in prompt] == row["bought"]
        assert set(row["bought"]) == {k for q, k in purchases if q == row["question"]}
    print("Payments and evidence verified:", money, sellers, closing["answer"])
    print("Numeric claims:", re.findall(r"\d+(?:\.\d+)?", closing["answer"]))
    if not (folder / "delivery.json").exists() or not (folder / "matched.json").exists():
        raise ValueError("Incomplete delivery or matched controls")
    check_delivery(folder)
    check_controls(folder, rounds)


def check_delivery(folder):
    delivered = load(folder / "delivery.json")
    values, sources, raw = facts_from_receipts(folder)
    assert delivered["sources"] == sources and delivered["raw"] == raw
    assert delivered["values"] == values and delivered["difference"] == values["June"] - values["May"]
    assert delivered["revised"] == events(folder / "delivery.jsonl")[-1]["output"]
    print("Verified delivery:", delivered["delivered"])


def check_controls(folder, rounds):
    if not (folder / "controls.json").exists():
        raise ValueError("Missing comparison records")
    controls = load(folder / "controls.json")
    trace = events(folder / "controls.jsonl")
    inspection = [r for r in trace if r["event"] == "inspection"]
    for i, (row, view) in enumerate(zip(rounds, inspection, strict=True), 1):
        offers = row["offers"]
        assert view["permission"] == "metadata"
        prompt = [r for r in trace if r["event"] == "model_input"][i-1]["request"]["messages"][1]["content"]
        assert all(o["metadata"] in prompt and o["body"] not in prompt for o in offers)
        assert view["offers"] == [dict(price=o["price"], visible=o["metadata"]) for o in offers]
        assert view["budget"] == row["budget"] and view["question"] == row["question"]
        group = [r for r in controls if r["round"] == i]
        assert {r["policy"] for r in group} == {"body", "metadata", "bm25", "oracle"}
        for item in group:
            assert item["question"] == row["question"] and item["budget"] == row["budget"]
            assert item["order"] == [o["id"] for o in offers]
            assert item["prices"] == [o["price"] for o in offers]
            assert item["spent"] == sum(o["price"] for o in offers if o["id"] in item["bought"])
            assert item["balance_if_executed"] == row["budget"] - item["spent"] >= 0
    left, right = load(folder / "position.json")
    assert left["order"] == right["order"][::-1]
    check_matched(folder, rounds, controls)
    print("Matched comparisons verified:", len(controls), "position pair:", left, right)


def check_matched(folder, rounds, controls):
    matched = load(folder / "matched.json")
    logs = events(folder / "matched.jsonl")
    displays = [r for r in logs if r["event"] == "display"]
    assert len(matched) == len(displays) == 8
    assert {(r["round"], r["inspect"], r["reverse"]) for r in matched} == {
        (n, flag, swap) for n in (1, 2) for flag in (False, True) for swap in (False, True)}
    outputs = iter(r["output"] for r in logs if r["event"] == "model_output")
    inputs = iter(r["request"] for r in logs if r["event"] == "model_input")
    for decision, display in zip(matched, displays, strict=True):
        original = rounds[decision["round"]-1]
        offers = original["offers"]
        if decision["reverse"]:
            offers = offers[::-1]
        assert decision["order"] == [o["id"] for o in offers]
        assert decision["budget"] == display["budget"] == original["budget"]
        assert decision["prices"] == [o["price"] for o in offers]
        assert display["question"] == original["question"]
        texts = [o["metadata"] + (o["body"] if decision["inspect"] else "") for o in offers]
        assert texts == [o["visible"] for o in display["offers"]]
        if display["reuse"]:
            assert not decision["inspect"] and not decision["reverse"]
            reference, = [r for r in controls if r["round"] == decision["round"]
                          and r["policy"] == "metadata"]
            assert decision["bought"] == reference["bought"]
        else:
            request = next(inputs)
            assert request["purchase"]["prices"] == decision["prices"]
            assert request["purchase"]["budget"] == decision["budget"]
            prompt = request["messages"][1]["content"]
            assert all(t in prompt for t in texts)
            assert all((o["body"] in prompt) == decision["inspect"] for o in offers)
            output = next(outputs)
            assert decision["bought"] == [o["id"] for i, o in enumerate(offers, 1)
                                          if f"Option {i}: Buy" in output]
        assert decision["spent"] == sum(o["price"] for o in offers if o["id"] in decision["bought"])
    assert next(outputs, None) is None and next(inputs, None) is None
    print("Paired visibility and order checks:", len(matched))


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
