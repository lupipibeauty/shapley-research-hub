"""Run one experiment and its fixed-state comparisons with a fresh local service."""
import argparse
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

import audit
import compare
import delivery
import market
import matched
from model import load

if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("source", type=Path)
    args.add_argument("engine", type=Path, help="Directory containing node_modules")
    args.add_argument("weight", type=Path)
    args.add_argument("folder", type=Path)
    opt = args.parse_args()
    config = load("config.json")
    url = urlsplit(config["url"])
    if url.hostname != "127.0.0.1":
        raise ValueError("Expected a loopback URL")
    entry = opt.engine / "full_market.mjs"
    entry.write_bytes(Path("local.mjs").read_bytes())
    command = ["node", str(entry), str(opt.weight), str(url.port), config["model"],
               str(config["threads"])]
    with subprocess.Popen(command, stdout=subprocess.PIPE, text=True, encoding="utf8") as server:
        try:
            for line in server.stdout:
                if line.strip() == "Ready":
                    break
            else:
                raise RuntimeError("Local service failed to start")
            market.run(opt.source, opt.folder)
            compare.run(opt.source, opt.folder)
            delivery.deliver(opt.folder)
            matched.run(opt.folder)
            audit.audit(opt.folder)
        finally:
            server.terminate()
