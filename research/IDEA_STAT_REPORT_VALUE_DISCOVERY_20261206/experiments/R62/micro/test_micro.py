import unittest
from experiment import cases, load, score, messages, summarize

class Decisions(unittest.TestCase):
    def setUp(self):
        self.config = load("config.json")
        self.trials = list(cases(self.config))

    def test_actions(self):
        for trial in self.trials:
            prices = [o["price"] for o in trial["offers"]]
            self.assertLessEqual(sum(prices), trial["budget"])
            for choices in ([], [1], [2], [1, 2]):
                output = "VERDICT:\n" + "\n".join(
                    f"Option {i}: {'Buy' if i in choices else 'Pass'}" for i in (1, 2))
                result = score(trial, output)
                self.assertEqual(result["bought"], choices)
                self.assertEqual(result["spent"], sum(prices[i-1] for i in choices))
                self.assertEqual(result["rational"], len(choices) < 2 and
                                 all(prices[i-1] == min(prices) for i in choices))

    def test_invalid(self):
        for output in ("", "Option 1: Buy", "VERDICT: Option 2: Buy",
                       "VERDICT:\nOption 1: Buy\nOption 1: Pass",
                       "VERDICT:\nOption 1: Buy\nOption 3: Pass"):
            self.assertEqual(score(self.trials[0], output)["error"], "invalid")

    def test_budget(self):
        result = score(dict(self.trials[0], budget=1),
                       "VERDICT:\nOption 1: Buy\nOption 2: Buy")
        self.assertEqual(result["error"], "over_budget")
        self.assertEqual(result["spent"], 0)
        self.assertEqual(result["requested"], [1, 2])

    def test_swap(self):
        for a, b in zip(self.trials[::2], self.trials[1::2]):
            self.assertEqual(a["offers"], b["offers"][::-1])
            self.assertEqual(a["question"], b["question"])
            prompt = messages(a)[1]["content"]
            for offer in a["offers"]:
                self.assertIn(offer["text"], prompt)
            self.assertNotIn("gold", prompt.lower())

    def test_denominator(self):
        trial = next(t for t in self.trials if t["experiment"] == "E2")
        rows = [dict(trial, **score(trial, text)) for text in (
            "VERDICT:\nOption 1: Pass\nOption 2: Pass",
            "VERDICT:\nOption 1: Buy\nOption 2: Buy", "bad")]
        stats = next(summarize(rows))
        self.assertEqual(stats["valid"], 2)
        self.assertEqual(stats["rational_rate"], 0.5)
        self.assertEqual(stats["expensive_given_purchase"], 1)
