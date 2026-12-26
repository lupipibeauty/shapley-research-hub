"""Launch the local CPU adapter for a single run, then release the model."""
import subprocess
import sys
from pathlib import Path
from experiment import load, run

if __name__ == "__main__":
    config = load("config.json")
    if config["url"] != "http://127.0.0.1:8000/v1/chat/completions" or config["key_env"]:
        raise ValueError("Expected local configuration")
    with subprocess.Popen(["node", sys.argv[3], sys.argv[1]], stdout=subprocess.PIPE,
                          text=True, encoding="utf8") as server:
        try:
            for line in server.stdout:
                if line.strip() == "Ready":
                    break
            else:
                raise RuntimeError("Local model failed to load")
            config["decode"] = "verdict_grammar_v1"
            config["max_tokens"] = 32
            run(config, "model", Path(sys.argv[2]))
        finally:
            server.terminate()
