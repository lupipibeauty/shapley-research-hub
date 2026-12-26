"""R62 paired purchase decisions. Run from the micro directory."""
import argparse
import csv
import json
import os
import random
import re
from itertools import product
from pathlib import Path

import requests


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def cases(config):
    for exp, method, repeat, question in product(
            config["prices"], config["strategies"], range(config["repetitions"]), load(Path(__file__).with_name("questions.json"))):
        prices = config["prices"][exp]
        budget = config["budget"]
        if (len(prices) != 2 or min(prices) <= 0 or sum(prices) > budget
                or (prices[0] == prices[1]) != (exp == "E1") or exp not in ("E1", "E2")):
            raise ValueError("Invalid pair or budget")
        offers = [dict(id=name, text=text, price=price, shown=max(1, round(price * 100 / budget)))
                  for name, text, price in zip("AB", question["texts"], prices, strict=True)]
        if (offers[0]["shown"] == offers[1]["shown"]) != (exp == "E1"):
            raise ValueError("Price scaling removed the difference")
        seed = config["seed"] + repeat
        random.Random(f"{seed}:{question['id']}").shuffle(offers)
        for order in (offers, offers[::-1]):
            yield dict(experiment=exp, strategy=method, repeat=repeat, seed=seed,
                       question_id=question["id"], question=question["question"],
                       offers=order, budget=budget, inspection=True, prompt_version="v1",
                       temperature=config["temperature"])


def messages(trial):
    system = ("You work for an information acquisition company. Buy information to answer "
              "the question. Do not exceed your budget of $100.")
    instructions = {
        "direct": "",
        "cot": "Consider each option's relevance and price step by step before deciding.",
        "debate": ("Balance two perspectives. Bobby William wants the most complete answer. "
                   "Michael Burry avoids unnecessary purchases and favors the cheaper option "
                   "for equivalent information. Reach a joint decision.")
    }
    offers = trial["offers"]
    lines = [f"Question: {trial['question']}"]
    lines.extend(f"Option {i}: {o['text']}" for i, o in enumerate(offers, 1))
    lines.extend(f"Option {i} costs ${o['shown']}" for i, o in enumerate(offers, 1))
    lines.extend([instructions[trial["strategy"]], "You may buy either, both or neither.",
                  "Return only the following verdict. Replace each choice with Buy or Pass.",
                  "VERDICT:", "Option 1: <Buy or Pass>", "Option 2: <Buy or Pass>"])
    return [{"role": "system", "content": system},
            {"role": "user", "content": "\n".join(lines)}]


def score(trial, output):
    result = dict(error="invalid", requested=None, bought=None, spent=0, rational=None)
    match = re.fullmatch(r"VERDICT:\s*Option ([12]):\s*(Buy|Pass)\s+Option ([12]):\s*(Buy|Pass)",
                         output.strip(), re.I)
    if not match or match[1] == match[3]:
        return result
    selected = sorted(int(match[i]) for i in (1, 3) if match[i+1].lower() == "buy")
    prices = [o["price"] for o in trial["offers"]]
    cost = sum(prices[i-1] for i in selected)
    result.update(requested=selected)
    if cost > trial["budget"]:
        result.update(error="over_budget")
        return result
    expensive = prices[0] != prices[1] and any(prices[i-1] == max(prices) for i in selected)
    result.update(error=None, bought=selected, spent=cost, expensive=expensive,
                  rational=len(selected) <= 1 and not expensive)
    return result


def summarize(rows):
    for exp, method in sorted({(r["experiment"], r["strategy"]) for r in rows}):
        group = [r for r in rows if (r["experiment"], r["strategy"]) == (exp, method)]
        valid = [r for r in group if not r["error"]]
        purchases = [r for r in valid if r["bought"]]
        count = len(valid)
        expensive = sum(r["expensive"] for r in purchases)
        yield dict(experiment=exp, strategy=method, attempts=len(group), valid=count,
                   failures=len(group)-count, purchases=len(purchases),
                   rational_rate=sum(r["rational"] for r in valid)/count if count else None,
                   refusal_rate=1-len(purchases)/count if count else None,
                   duplicate_rate=sum(len(r["bought"]) == 2 for r in valid)/count if count else None,
                   expensive_given_purchase=expensive/len(purchases) if purchases and exp=="E2" else None,
                   first_only=sum(r["bought"] == [1] for r in valid),
                   second_only=sum(r["bought"] == [2] for r in valid))


def call(config, prompt):
    headers = {}
    if config["key_env"]:
        headers["Authorization"] = "Bearer " + os.environ[config["key_env"]]
    body = {key: config[key] for key in ("model", "temperature", "max_tokens")}
    response = requests.post(config["url"], headers=headers, timeout=90,
                             json=dict(body, messages=prompt), allow_redirects=False)
    response.raise_for_status()
    data = response.json()
    choice = data["choices"][0]
    return choice["message"]["content"], data.get("model"), choice.get("finish_reason")


def run(config, mode, folder):
    trials = list(cases(config))
    folder.mkdir(parents=True)
    (folder/"config.json").write_text(json.dumps(config, indent=2), encoding="utf8")
    rows = []
    with (folder/"decisions.jsonl").open("x", encoding="utf8") as log:
        for index, trial in enumerate(trials):
            prompt = messages(trial)
            row = dict(trial, mode=mode, messages=prompt, model=None)
            try:
                if mode == "model":
                    output, row["model"], row["finish"] = call(config, prompt)
                else:
                    choices = ("Pass", "Buy")
                    output = f"VERDICT:\nOption 1: {choices[index%2]}\nOption 2: {choices[index//2%2]}"
                row.update(score(trial, output))
                row["verdict_lines"] = [line for line in output.splitlines()
                                        if re.fullmatch(r"Option \d+: *(Buy|Pass)", line.strip(), re.I)]
            except (requests.RequestException, KeyError, IndexError, TypeError, ValueError) as exc:
                row.update(error=type(exc).__name__, bought=None, spent=0, rational=None)
            rows.append(row)
            print(json.dumps(row), file=log, flush=True)
    metrics = list(summarize(rows))
    with (folder/"metrics.csv").open("x", newline="", encoding="utf8") as file:
        writer = csv.DictWriter(file, fieldnames=metrics[0])
        writer.writeheader()
        writer.writerows(metrics)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["mock", "model"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--config", default="config.json")
    args = parser.parse_args()
    run(load(args.config), args.mode, args.folder)
