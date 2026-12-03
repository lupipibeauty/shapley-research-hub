from pathlib import Path
import importlib.util, itertools, json, hashlib
ROOT = Path(__file__).resolve().parents[1]
e5 = ROOT.parents[1] / "E5" / "run_e5.py"
spec = importlib.util.spec_from_file_location("e5_generator", e5)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
instances = [mod.make_instance(r,q,rho,"equal",0) for r,q,rho in itertools.product(mod.RS,mod.QS,mod.RHOS)]
raw = json.dumps(instances, ensure_ascii=False).encode("utf-8")
assert hashlib.sha256(raw).hexdigest()=="dee6bb92184dc386556eb0e6a04d5872cfaf38ccf165e765f7de67f4773c0d00", "Frozen E5 input differs; use original ZIP."
out = ROOT/"e5_representative_instances.json"
if out.exists() and out.read_bytes()!=raw:
    raise RuntimeError("Refusing to overwrite different frozen input.")
out.write_bytes(raw)
print("27 instances; frozen E5 SHA-256 verified:",out)
