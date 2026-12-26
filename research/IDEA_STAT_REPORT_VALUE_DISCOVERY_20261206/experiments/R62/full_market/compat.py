"""Adapters for the frozen author checkout. Install only in a dedicated process."""
import ast
import json
import runpy
import subprocess
import sys
from dataclasses import fields
from pathlib import Path
from types import ModuleType
from typing import List

import numpy as np
from nltk import word_tokenize
from rank_bm25 import BM25Okapi
from scipy.stats import rankdata

from model import load


def number(value, allow_none=False):
    if value is None and allow_none:
        return None
    if isinstance(value, np.ndarray) and value.size == 1:
        return value.item()
    if isinstance(value, np.number):
        return value.item()
    if isinstance(value, (int, float)):
        return value
    raise TypeError(value)


def from_dict(cls, values):
    return cls(**{f.name: values[f.name] for f in fields(cls) if f.name in values})


def dump_dict(data, path):
    Path(path).write_text(json.dumps(data, indent=2, default=number), encoding="utf8")


def module(name, **attrs):
    result = ModuleType(name)
    vars(result).update(attrs)
    sys.modules[name] = result
    return result


def tokenize(text):
    return word_tokenize(text.lower(), preserve_line=True)


def bm25_selector(source):
    # The original function uses only these globals, without the model runtime.
    tree = ast.parse((source / "bazaar/lem_utils.py").read_text(encoding="utf8"))
    name = "select_quotes_with_bm25_heuristic"
    function = next(f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name == name)
    namespace = dict(List=List, word_tokenize=tokenize, rankdata=rankdata, BM25Okapi=BM25Okapi)
    exec(compile(ast.Module(body=[function], type_ignores=[]), "lem_utils.py", "exec"), namespace)
    return namespace[name]


def install(source, config, session):
    revision = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"],
                                       text=True).strip()
    if revision != config["source_revision"]:
        raise ValueError("Unexpected upstream revision")
    paths = ["bazaar", "scripts/speedmain.py"]
    if subprocess.check_output(["git", "-C", str(source), "status", "--porcelain", "--", *paths]):
        raise ValueError("Modified upstream code")
    sys.path.insert(0, str(source))
    module("bazaar.py_utils", dump_dict=dump_dict, load_dict=load, root_dir_slash=Path,
           dataclass_from_dict=from_dict, PathType=Path, ensure_number=number)

    utils = module("bazaar.lem_utils", select_quotes_with_bm25_heuristic=bm25_selector(source),
                   default_llm_name=lambda set_to=None: config["model"],
                   default_embedding_name=lambda set_to=None: "disabled",
                   default_reranker_name=lambda set_to=None: "disabled",
                   select_quotes_with_debate=session.choose, synthesize_answer=session.answer,
                   select_follow_up_question=session.follow_up, refine_answer=session.refine)

    def disabled(*args, **kwargs):
        raise NotImplementedError("Only retrieval with BM25 and purchased evidence is enabled")

    for key in ("get_closed_book_answer", "get_open_book_answer", "rerank_quotes",
                "global_embedding_manager"):
        setattr(utils, key, disabled)

    class Experiment:
        def auto_setup(self):
            self.log_directory = session.folder

        def get(self, name, default=None):
            return session.settings.get(name, default)

        def set_printer(self, printer):
            self.print = printer

        def run(self):
            self.simulate()
            self.extract_follow_up_graph_summary()

    module("speedrun", BaseExperiment=Experiment, IOMixin=object,
           register_default_dispatch=lambda fn: fn)
    from bazaar import database
    database.word_tokenize = tokenize
    from bazaar import runner as original
    from bazaar.runner import SimulationRunner
    build_sellers = original.build_authors_and_institutions

    def authors_only(**kwargs):
        authors, _ = build_sellers(**kwargs)
        return authors, []

    original.build_authors_and_institutions = authors_only
    original_build = SimulationRunner._build

    def build(runner):
        original_build(runner)
        session.observe(runner.bazaar)

    SimulationRunner._build = build
    runpy.run_path(str(source / "scripts/speedmain.py"), run_name="__main__")
