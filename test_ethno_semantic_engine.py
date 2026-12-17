import json
from pathlib import Path
import pytest
import ethno_semantic_engine as mod
from ethno_semantic_engine import Invention

CASES = json.loads(Path(__file__).with_name("ethno_semantic_engine.cases.json").read_text())["cases"]

def _unwrap(got, exp_val):
    if isinstance(got, dict) and "status" in got and "result" in got:
        if exp_val in ("ok", "error") and not isinstance(got["result"], str):
            return got["status"]
        return got["result"]
    return got

@pytest.mark.parametrize("case", CASES, ids=[f"{i}_{c['call']}" for i, c in enumerate(CASES)])
def test_verified_contract_case(case):
    inv = Invention()
    for s in case.get("setup", []):
        getattr(inv, s["call"])(*s.get("args", []))
    raw = getattr(inv, case["call"])(*case.get("args", []))
    exp = case["expect"]
    got = _unwrap(raw, exp.get("value"))
    if exp["type"] == "equals":
        assert got == exp["value"]
    elif exp["type"] == "approx":
        assert abs(float(got) - float(exp["value"])) <= exp.get("tol", 1e-3)
    elif exp["type"] == "in_range":
        val = next((v for v in got.values() if isinstance(v, (int, float)) and not isinstance(v, bool)), got) if isinstance(got, dict) else got
        assert exp["min"] <= float(val) <= exp["max"]
    elif exp["type"] == "contains":
        assert (isinstance(raw, dict) and exp["value"] in raw) or (isinstance(got, (dict, list, str)) and exp["value"] in got)
    elif exp["type"] == "type":
        assert type(got).__name__ == exp["value"]

def test_standalone_benchmark():
    if hasattr(mod, "benchmark"):
        score = mod.benchmark()
        assert isinstance(score, (int, float)) and score > 0.0
