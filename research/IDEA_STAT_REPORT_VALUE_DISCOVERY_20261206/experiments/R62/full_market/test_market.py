import json
import subprocess
import unittest
from pathlib import Path
from unittest.mock import Mock

from compare import benchmark, evaluate
from model import LocalModel, load


class Purchases(unittest.TestCase):
    def setUp(self):
        self.model = LocalModel(load("config.json"), Mock())
        self.offers = [dict(price=p, visible="sample") for p in (2, 4, 3)]

    def test_constraints(self):
        script = """import {combinations} from './local.mjs';
        console.log(JSON.stringify([combinations([2,4,3],5),combinations([2],2),
                                     combinations([1,1,1,1],4)]))"""
        choices = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", script],
                                                     cwd=Path(__file__).parent))
        self.assertEqual(set(choices[0]), {"0", "1", "2", "3", "1,3"})
        self.assertEqual(choices[1], ["0", "1"])
        self.assertEqual(len(choices[2]), 16)

    def test_choice(self):
        self.model.call = Mock(return_value="VERDICT:\nOption 1: Buy\nOption 2: Pass\nOption 3: Buy")
        self.assertEqual(self.model.choose("Q", self.offers, 5), [1, 3])
        with self.assertRaises(ValueError):
            self.model.choose("Q", self.offers, 4)
        self.model.call = Mock(return_value="VERDICT:\nOption 1: Pass")
        self.assertEqual(self.model.choose("Q", self.offers[:1], 5), [])
        with self.assertRaises(ValueError):
            self.model.choose("Q", self.offers, 5)

    def test_reject_ambiguous_month(self):
        rows = [dict(question="Compare May and June", offers=[], budget=15)]
        with self.assertRaisesRegex(ValueError, "exactly one"):
            evaluate(rows, load("market.json"), Mock(), Mock(), Mock())

    def test_oracle(self):
        offers = [dict(id=k, price=p) for k, p in zip("ABC", (2, 4, 1))]
        facts = {"A": "May", "B": "May", "C": None}
        self.assertEqual(benchmark(offers, "May", facts, 4), ["A"])
        self.assertEqual(benchmark(offers, "May", facts, 1), [])
