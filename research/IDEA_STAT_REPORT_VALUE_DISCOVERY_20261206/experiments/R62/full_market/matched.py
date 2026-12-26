"""Add the body to identical metadata, then swap the two complete offers."""
import json
import sys
from pathlib import Path

from model import LocalModel, load


def run(folder):
    controls = load(folder / "controls.json")
    rounds = load(folder / "rounds.json")
    results = []
    with (folder / "matched.jsonl").open("x", encoding="utf8") as trace:
        def log(event, **details):
            print(json.dumps(dict(event=event, **details)), file=trace, flush=True)
        model = LocalModel(load(folder / "config.json"), log)
        for number, row in enumerate(rounds, 1):
            budget = row["budget"]
            question = row["question"]
            # Reuse the already observed metadata action on exactly the same display.
            reference, = [r for r in controls if r["round"] == number and r["policy"] == "metadata"]
            for reverse in (False, True):
                offers = row["offers"][::-1] if reverse else row["offers"]
                for inspect in (False, True):
                    visible = [dict(price=o["price"], visible=o["metadata"] + (o["body"] if inspect else ""))
                               for o in offers]
                    reuse = not inspect and not reverse
                    log("display", round=number, inspect=inspect, reverse=reverse, reuse=reuse,
                        offers=visible, question=question, budget=budget)
                    if reuse:
                        bought = reference["bought"]
                    else:
                        indices = model.choose(question, visible, budget)
                        bought = [offers[i-1]["id"] for i in indices]
                    cost = sum(o["price"] for o in offers if o["id"] in bought)
                    result = dict(round=number, inspect=inspect, reverse=reverse,
                                  order=[o["id"] for o in offers], budget=budget,
                                  prices=[o["price"] for o in offers], bought=bought, spent=cost)
                    log("choice", **result)
                    results.append(result)
    (folder / "matched.json").write_text(json.dumps(results, indent=2), encoding="utf8")


if __name__ == "__main__":
    run(Path(sys.argv[1]))
