"""Consistency checks. Exit code 1 if anything fails.  Run:  python3 scripts/check.py
Checks: (1) generated files are up to date, (2) machine capacity for each design,
(3) key numbers in hand-written prose and in guide/index.html match data/, (4) front matter, (5) links."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
import model as m  # noqa: E402

ROOT = m.ROOT
fails = []


def fail(msg):
    fails.append(msg)
    print("FAIL:", msg)


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


# 1. generated files
for p, new in build.targets().items():
    if build.current(p) != new:
        fail("{} is out of date: run python3 scripts/build.py".format(p))

# 2. capacity and flow consistency
print("capacity (steady state, kg/min):")
for mod, machine, need, cap, util in m.capacity_report():
    flag = ""
    if util > 1.0 + 1e-9:
        flag = "  <-- OVER CAPACITY"
        fail("{} {}: needs {:.1f} kg/min, capacity {}".format(mod, machine, need, cap))
    print("  {:11s} {:18s} need {:6.1f}  cap {:5.0f}  {:4.0f}%{}".format(mod, machine, need, cap, util * 100, flag))
for mod, row in m.modules.items():
    d, o = int(row["dust_in_per_min"]), int(row["output_per_min"])
    expect = d // 2 if mod == "refined" else d // 3
    if o != expect:
        fail("modules.csv: {} output {} but dust-limited output is {}".format(mod, o, expect))
if int(m.modules["refined"]["dust_in_per_min"]) != m.MODULE_DUST or int(m.modules["glass_half"]["dust_in_per_min"]) * 2 != m.MODULE_DUST:
    fail("module sizes do not match MODULE_DUST")

# 3. numbers in prose
B = m.B
expect = {
    "docs/01-checklist-first-modules.md": [m.usd(B["Refined module"]["cost"]), m.usd(B["Glass half"]["cost"])],
    "docs/02-refined-stone-module.md": [m.usd(B["Refined module"]["cost"]), "{} kW".format(B["Refined module"]["kw"])],
    "docs/03-glass-panel-module.md": [m.usd(B["Glass half"]["cost"]), "{} kW".format(B["Glass half"]["kw"]), m.usd(B["Glass module"]["cost"]), "{} kW".format(B["Glass module"]["kw"])],
    "docs/07-full-rate-glass-block.md": [m.usd(B["Full-rate glass block"]["cost"]), "{} kW".format(B["Full-rate glass block"]["kw"])],
    "docs/05-power-and-costs.md": [m.num(m.grid["generation_kw"]) + " kW", m.num(m.grid["storage_kwh"]) + " kWh", "{:.2f}".format(m.charge_factor())],
    "docs/04-scaling-trunk-and-upgrades.md": [m.usd(m.base_value_per_min("3 Refined modules")) + "/min"],
}
guide = []
for t in m.trunk_rows():
    n = t["modules"]
    guide += [m.usd(m.module_cost("refined") * n), m.usd(B["Glass module"]["cost"] * n), "{} kW".format(m.num(B["Refined module"]["kw"] * n)), "{} kW".format(m.num(B["Glass module"]["kw"] * n))]
guide += [m.usd(B["Full-rate glass block"]["cost"]), "{} kW".format(B["Full-rate glass block"]["kw"])]
for s in m.scenarios():
    guide += ["{} kW".format(m.num(s["need"]))] + ([m.usd(s["cost"])] if s["extra"] else [])
expect["guide/index.html"] = sorted(set(guide))
for p, strings in expect.items():
    text = read(p)
    for s in strings:
        if s not in text:
            fail("{} does not contain {!r} (data says so)".format(p, s))

# 4. front matter
KEYS = ["title", "topic", "tags", "status"]
for folder in ("docs", "reference", "reports"):
    for p in build.md_files(folder):
        try:
            d = build.front(p)
        except Exception:
            fail("{}: front matter missing or malformed".format(p))
            continue
        for k in KEYS:
            if k not in d or not d[k]:
                fail("{}: front matter lacks {}".format(p, k))

# 5. links
for folder in ("", "docs", "reference", "reports"):
    base = os.path.join(ROOT, folder)
    for f in sorted(os.listdir(base)):
        if not f.endswith(".md"):
            continue
        p = os.path.join(folder, f)
        for target in re.findall(r"\]\(([^)\s]+)\)", read(p)):
            if target.startswith(("http", "#", "mailto")):
                continue
            t = target.split("#")[0]
            if t and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(os.path.join(ROOT, p)), t))):
                fail("{}: broken link {}".format(p, target))

print()
print("{} problem(s)".format(len(fails)) if fails else "all checks passed")
sys.exit(1 if fails else 0)
