"""Position effects within matched pairs of valid decisions."""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def compare(rows):
    groups = defaultdict(Counter)
    for left, right in zip(rows[::2], rows[1::2], strict=True):
        keys = ("experiment", "strategy", "question_id", "seed")
        assert all(left[key] == right[key] for key in keys)
        assert left["offers"] == right["offers"][::-1]
        group = groups[left["experiment"], left["strategy"]]
        group["pairs"] += 1
        if left["error"] or right["error"]:
            group["failed_pairs"] += 1
        elif len(left["bought"]) != 1 or len(right["bought"]) != 1:
            group["other_pairs"] += 1
        elif left["bought"] == right["bought"]:
            group["same_position"] += 1
        else:
            group["same_offer"] += 1
    for (exp, strategy), counts in groups.items():
        fields = ("pairs", "failed_pairs", "other_pairs", "same_position", "same_offer")
        yield dict(experiment=exp, strategy=strategy, **{field: counts[field] for field in fields})


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    rows = [json.loads(line) for line in (folder / "decisions.jsonl").read_text().splitlines()]
    pairs = list(compare(rows))
    with (folder / "pairs.csv").open("x", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=pairs[0])
        writer.writeheader()
        writer.writerows(pairs)
