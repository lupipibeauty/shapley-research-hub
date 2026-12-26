"""Offline integration check using saved responses. Never counts as new inference."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import audit
import compare
import delivery
import market
import matched
from model import load


def replay(source, reference):
    exchanges = []
    full = (reference / "controls.json").exists()
    for name in (("events", "controls", "delivery", "matched") if full else ("events",)):
        rows = audit.events(reference / (name + ".jsonl"))
        requests = [row["request"] for row in rows if row["event"] == "model_input"]
        outputs = [row for row in rows if row["event"] == "model_output"]
        exchanges.extend(zip(requests, outputs, strict=True))
    recorded = iter(exchanges)

    class Response:
        def __init__(self, output):
            self.output = output

        def raise_for_status(self):
            pass

        def json(self):
            return dict(model=self.output["model"], choices=[
                dict(message=dict(content=self.output["output"]), finish_reason=self.output["finish"])])

    def respond(url, json, **kwargs):
        request, output = next(recorded)
        assert json == request, (json, request)
        return Response(output)

    with TemporaryDirectory() as root, patch("requests.Session.post", side_effect=respond):
        temp = Path(root) / "replay"
        market.run(source, temp, reference / "config.json")
        if full:
            compare.run(source, temp)
            delivery.deliver(temp)
            matched.run(temp)
            audit.audit(temp)
        assert next(recorded, None) is None
        for path in reference.glob("*.json"):
            assert load(temp / path.name) == load(path), path.name
        for path in reference.glob("*.jsonl"):
            assert audit.events(temp / path.name) == audit.events(path), path.name
    print("Offline replay passed:", len(exchanges), "saved responses")


if __name__ == "__main__":
    replay(Path(sys.argv[1]), Path(sys.argv[2]))
