"""Deterministic integration test of the original market. No inference."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from audit import events
from market import run
from model import LocalModel, load


def fixture(stage, prompt, purchase=None):
    if stage == "purchase":
        assert sorted(purchase["prices"]) == [2, 3, 4]
        return "VERDICT:\n" + "\n".join(
            f"Option {i}: {'Buy' if price == 2 else 'Pass'}"
            for i, price in enumerate(purchase["prices"], 1))
    if stage == "answer":
        assert "transit time" not in prompt
        return "May: 8" if "May" in prompt else "June: 12"
    if stage == "follow_up":
        return "What is the freight rate for June?"
    if stage == "refine":
        assert "May: 8" in prompt and "June: 12" in prompt
        return "Increase of 4."
    raise ValueError(stage)


if __name__ == "__main__":
    with TemporaryDirectory() as temp, patch.object(LocalModel, "call", side_effect=fixture):
        target = Path(temp) / "test"
        run(Path(sys.argv[1]), target, "three.json")
        trace = events(target / "events.jsonl")
        assert [r["id"] for r in trace if r["event"] == "settle"] == ["may-a", "jun-a"]
        assert all(len(r["offers"]) == 3 for r in load(target / "rounds.json"))
        assert trace[-1]["buyer_balance"] == 14
        print("Deterministic three-seller test passed")
