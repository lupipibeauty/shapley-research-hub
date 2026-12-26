"""Post-market check for the synthetic freight task. Never read the hidden answer key."""
import json
import re
import sys
from pathlib import Path

from model import LocalModel, load


def facts_from_receipts(folder):
    summary = load(folder / "bazaar_summary.json")
    buyer, = summary["buyer_agents"]
    values = {}
    sources = []
    for receipt in buyer["accepted_quotes"]:
        for block in receipt["answer_blocks"]:
            match = re.search(r"\b(May|June) freight rate(?:: | was )(\d+) credits per box\b",
                              block["content"])
            if match:
                month, number = match.groups()
                if month in values and values[month] != int(number):
                    raise ValueError("Conflicting purchased rates")
                values[month] = int(number)
                sources.append(block["block_id"])
    if set(values) != {"May", "June"}:
        raise ValueError("Incomplete paid evidence")
    return values, sources, buyer["principal"]["answer"]["text"]


def deliver(folder):
    values, sources, raw = facts_from_receipts(folder)
    may, june = values["May"], values["June"]
    change = june - may
    trend = "increase" if change > 0 else "decrease" if change < 0 else "no change"
    checked = (f"May: {may} credits per box. June: {june} credits per box. "
               f"June minus May: {change:+d} credits per box ({trend}).")
    with (folder / "delivery.jsonl").open("x", encoding="utf8") as trace:
        def log(event, **fields):
            print(json.dumps(dict(event=event, **fields)), file=trace, flush=True)
        model = LocalModel(load(folder / "config.json"), log)
        log("verified_facts", sources=sources, values=values, difference=change)
        revised = model.call("refine", f"Verified facts: {checked} "
                             "State only these facts in one short sentence. Do not calculate.")
        # The checked statement is the authoritative delivery. Keep both model drafts for review.
        record = dict(raw=raw, revised=revised, delivered=checked, sources=sources,
                      values=values, difference=change, unit="credits per box")
        (folder / "delivery.json").write_text(json.dumps(record, indent=2), encoding="utf8")
        print(checked)
        print("Model revision:", revised)


if __name__ == "__main__":
    deliver(Path(sys.argv[1]))
