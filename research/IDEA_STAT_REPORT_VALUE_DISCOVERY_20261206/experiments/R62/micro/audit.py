"""Recompute outcomes independently from the recorded choices."""
import csv
import sys
import json
from collections import Counter
from pathlib import Path

from experiment import cases, load, messages, summarize


def audit(folder):
    config = load(folder / "config.json")
    rows = [json.loads(line) for line in (folder / "decisions.jsonl").read_text().splitlines()]
    totals = Counter()
    for trial, row in zip(cases(config), rows, strict=True):
        assert all(row[k] == v for k, v in trial.items())
        assert messages(trial) == row["messages"]
        if row["error"]:
            assert row["rational"] is None and row["bought"] is None
            totals[row["error"]] += 1
            continue
        assert row["mode"] == "mock" or row["model"] == config["model"]
        bought = row["bought"]
        prices = [offer["price"] for offer in trial["offers"]]
        assert row["spent"] == sum(prices[i-1] for i in bought) <= trial["budget"]
        assert row["rational"] == (not bought or
                                   (len(bought) == 1 and row["spent"] == min(prices)))
        assert row["expensive"] == (max(prices) != min(prices) and
                                   any(prices[i-1] == max(prices) for i in bought))
        totals["valid"] += 1
    with (folder / "metrics.csv").open() as file:
        for stats, line in zip(summarize(rows), csv.DictReader(file), strict=True):
            assert {k: "" if v is None else str(v) for k, v in stats.items()} == line
    print(folder, totals)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        audit(Path(path))
