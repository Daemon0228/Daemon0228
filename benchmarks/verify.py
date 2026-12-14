"""Recompute the profile numbers with Python 3.10+ and no network calls."""
from pathlib import Path
import csv
from statistics import mean
from collections import Counter

def read(name):
    with Path(__file__).with_name(name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))

runs = read("runs.csv")
last = {(r["batch"], r["task"], r["strategy"]): r for r in runs}
assert len(last) == 356 and len(runs) == 376
print("Selected by batch", Counter(r["batch"] for r in last.values()))
hard = [r for r in last.values() if r["batch"] == "hard2"]
assert len(hard) == 40
def summary(rows):
    for name in ["baseline", "summarize", "spill", "spill_append"]:
        group = [r for r in rows if r["strategy"] == name]
        assert {r["task"] for r in group} == {f"h{i:02}" for i in range(1, 11)}
        cost = mean(float(r["estimated_CNY"]) for r in group)
        peak = mean(int(r["peak_tokens"]) for r in group)
        if name == "baseline":
            base_cost, base_peak = cost, peak
        print(f"{name:14s} {cost:.6f} CNY  {peak:.1f} tokens  {cost/base_cost:.3f}x  {peak/base_peak-1:+.1%}")
print("Last result per task and strategy")
summary(hard)
print("Sensitivity check: first result instead")
first = {(r["task"],r["strategy"]): r for r in reversed(runs) if r["batch"] == "hard2"}
summary(list(first.values()))

rates = read("rates.csv")
for audit in read("audit.csv"):
    shards = audit["shards"]
    stages = [r for r in rates if r["shards"] == shards]
    accepted = []
    for r in stages:
        target = int(r["target_rps"])
        count = int(r["requests"])
        passed = (int(r["dropped"]) == 0 and float(r["http_failure_rate"]) == 0
                  and int(r["successes"]) == count and abs(target * int(r["seconds"]) - count) <= 1)
        assert passed == bool(int(r["passed"]))
        if passed:
            accepted.append(target)
    wait = int(audit["row_lock_ms"]) / int(audit["settled_bills"])
    assert audit["ledger_mismatches"] == "0" and audit["audit_passed"] == "1"
    assert max(accepted) == {"1":20,"8":80}[shards]
    print(f"{shards} shard(s)  highest passing rate {max(accepted)} req/s  row lock wait {wait:.1f} ms/bill")
