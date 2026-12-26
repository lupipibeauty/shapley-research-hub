"""Local-only OpenAI-style chat adapter. No model is used for accounting."""
import json
from pathlib import Path
from urllib.parse import urlsplit

import requests


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


class LocalModel:
    def __init__(self, config, log):
        self.config = config
        self.log = log
        url = urlsplit(config["url"])
        if url.scheme != "http" or url.hostname != "127.0.0.1" or url.username:
            raise ValueError("Only the local CPU service is enabled")
        self.http = requests.Session()
        self.http.trust_env = False

    def call(self, stage, prompt, purchase=None):
        system = "You are a careful buyer."
        if stage == "purchase":
            system = ("You work for an information acquisition company. Buy information to answer "
                      "the question. Do not exceed your budget of $100.")
        request = dict(model=self.config["model"], temperature=self.config["temperature"],
                       max_tokens=self.config["max_tokens"][stage],
                       messages=[dict(role="system", content=system),
                                 dict(role="user", content=prompt)])
        if purchase is not None:
            request["purchase"] = purchase
        self.log("model_input", stage=stage, request=request)
        response = self.http.post(self.config["url"], json=request, timeout=180, allow_redirects=False)
        response.raise_for_status()
        result = response.json()
        choice = result["choices"][0]
        output = choice["message"]["content"].strip()
        self.log("model_output", stage=stage, model=result["model"], output=output,
                 finish=choice["finish_reason"])
        if result["model"] != self.config["model"] or not output:
            raise ValueError("Empty response or model mismatch")
        return output

    def choose(self, question, offers, budget):
        lines = [f"Question: {question}"]
        lines += [f"Option {i}: {offer['visible']}" for i, offer in enumerate(offers, 1)]
        lines += [f"Option {i} costs ${max(1, round(offer['price'] * 100 / budget))}"
                  for i, offer in enumerate(offers, 1)]
        lines += ["", "You may buy either, both or neither." if len(offers) == 2
                  else "You may buy any number of options, or none.",
                  "Return only the following verdict. Replace each choice with Buy or Pass."]
        lines.append("VERDICT:")
        lines += [f"Option {i}: <Buy or Pass>" for i in range(1, len(offers)+1)]
        prices = [offer["price"] for offer in offers]
        result = self.call("purchase", "\n".join(lines), dict(prices=prices, budget=budget))
        lines = result.splitlines()
        if len(lines) != len(prices)+1 or lines[0] != "VERDICT:":
            raise ValueError("Invalid choice")
        indices = []
        for i, line in enumerate(lines[1:], 1):
            if line == f"Option {i}: Buy":
                indices.append(i)
            elif line != f"Option {i}: Pass":
                raise ValueError("Unexpected option or action")
        if sum(prices[i-1] for i in indices) > budget:
            raise ValueError("Over budget")
        return indices
