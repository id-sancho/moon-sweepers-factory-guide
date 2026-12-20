"""Loads data/*.csv and computes every derived number. Standard library only."""
import csv
import math
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_TRUNK_ITEMS = 90  # trunk table starts at Mk 3
MODULE_DUST = 60      # dust per specialty module


def rows(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def usd(n):
    return "${:,.0f}".format(n)


def num(n):
    return "{:,.0f}".format(n)


def half_up(x):
    return int(math.floor(x + 0.5))


recipes = {r["machine"]: r for r in rows("recipes.csv")}
prices = {r["item"]: int(r["standard_price_usd"]) for r in rows("prices-standard.csv")}
price_notes = {r["item"]: r["note"] for r in rows("prices-standard.csv")}
belts = rows("belts.csv")
products = {r["product"]: r for r in rows("products.csv")}
grid = {r["key"]: float(r["value"]) for r in rows("grid.csv")}
modules = {r["module"]: r for r in rows("modules.csv")}
machines_in = {}
for r in rows("module-machines.csv"):
    machines_in.setdefault(r["module"], {})[r["machine"]] = int(r["count"])
build_defs = {}
for r in rows("build-defs.csv"):
    build_defs.setdefault(r["build"], []).append((r["module"], int(r["qty"])))
scenario_defs = {}
for r in rows("power-scenarios.csv"):
    scenario_defs.setdefault(r["scenario"], []).append((r["build"], int(r["qty"])))


def price_of(machine):
    return prices[re.sub(r"\s*\(.*\)", "", machine)]


def module_cost(m):
    return sum(price_of(k) * c for k, c in machines_in[m].items())


def module_kw(m):
    return sum(int(recipes[k]["power_kw"]) * c for k, c in machines_in[m].items())


def module_machine_count(m):
    return sum(machines_in[m].values())


SHORT = {"Pressure Chamber": "Chamber", "Stone Press": "Press", "Furnace": "Furnace", "Forming Press": "Forming Press"}


PLURAL = {"Chamber": "Chambers", "Press": "Presses", "Crusher": "Crushers", "Furnace": "Furnaces", "Forming Press": "Forming Presses"}


def machine_text(counts):
    agg = {}
    for k, c in counts.items():
        key = "Crusher" if k.startswith("Crusher") else SHORT[k]
        agg[key] = agg.get(key, 0) + c
    order = ["Chamber", "Press", "Crusher", "Furnace", "Forming Press"]
    out = []
    for k in order:
        if k in agg:
            n = agg[k]
            out.append("{} {}".format(n, PLURAL[k] if n > 1 else k))
    return ", ".join(out)


def builds():
    out = {}
    for name, parts in build_defs.items():
        cost = kw = dust = outp = 0
        agg = {}
        unit = None
        for mod, q in parts:
            cost += module_cost(mod) * q
            kw += module_kw(mod) * q
            dust += int(modules[mod]["dust_in_per_min"]) * q
            outp += int(modules[mod]["output_per_min"]) * q
            unit = modules[mod]["output_unit"]
            for k, c in machines_in[mod].items():
                agg[k] = agg.get(k, 0) + c * q
        out[name] = dict(cost=cost, kw=kw, dust=dust, out=outp, unit=unit, machines=agg,
                         n_machines=sum(agg.values()))
    return out


B = builds()


def base_value_per_min(build):
    b = B[build]
    return b["out"] * int(products[b["unit"]]["base_price_per_item_usd"])


def charge_factor():
    return 1 + 1 / grid["charge_efficiency"]


def scenarios():
    res = []
    for name, parts in scenario_defs.items():
        load = grid["base_load_kw"] + sum(B[b]["kw"] * q for b, q in parts)
        night = load * grid["night_minutes"] / 60
        need = load * charge_factor()
        extra = max(0, math.ceil((need - grid["generation_kw"]) / grid["solar_panel_kw"]))
        res.append(dict(name=name, load=half_up(load), night=half_up(night), need=half_up(need),
                        extra=extra, cost=extra * int(grid["solar_panel_usd"]),
                        night_cover=grid["storage_kwh"] / night))
    return res


def trunk_rows():
    res = []
    for b in belts:
        if not b["items_per_min"] or int(b["items_per_min"]) < MIN_TRUNK_ITEMS:
            continue
        items = int(b["items_per_min"])
        n = items // MODULE_DUST
        r = dict(tier=b["tier"], items=items, modules=n, refined=n * int(modules["refined"]["output_per_min"]),
                 panels=n * 2 * int(modules["glass_half"]["output_per_min"]))
        if b["player_estimate_items"]:
            e = int(b["player_estimate_items"])
            r["est"] = (e, e // MODULE_DUST, e - (e // MODULE_DUST) * MODULE_DUST)
        res.append(r)
    return res


# ---------- generated table text ----------
def t_recipes():
    h = ["| Machine | Input per cycle | Output per cycle | Cycle | Power | Max output/min |", "|---|---|---|---:|---:|---:|"]
    for r in recipes.values():
        h.append("| {} | {} | {} | {} s | {} kW | {} |".format(r["machine"], r["input"], r["output"], r["cycle_s"], r["power_kw"], r["max_output_per_min"]))
    return "\n".join(h)


def t_prices():
    h = ["| Item | Standard price |", "|---|---:|"]
    for k, v in prices.items():
        extra = " ({})".format(price_notes[k]) if price_notes[k] else ""
        h.append("| {} | {}{} |".format(k, usd(v), extra))
    return "\n".join(h)


UNIT_TEXT = {"Refined Stone": "Refined Stone items", "Glass Panel": "Glass Panels"}


def t_builds():
    h = ["| Build | Machines | Cost (Standard) | Rated power | Dust in/min | Output/min |", "|---|---|---:|---:|---:|---|"]
    for name, b in B.items():
        h.append("| {} | {} | {} | {} kW | {} | {} {} |".format(name, machine_text(b["machines"]), usd(b["cost"]), num(b["kw"]), b["dust"], b["out"], UNIT_TEXT[b["unit"]]))
    return "\n".join(h)


def t_power():
    h = ["| Build | Load with base | Night energy ({} min) | Generation needed | Extra L panels | Panel cost |".format(int(grid["night_minutes"])), "|---|---:|---:|---:|---:|---:|"]
    for s in scenarios():
        h.append("| {} | {} kW | {} kWh | {} kW | {} | {} |".format(s["name"], num(s["load"]), num(s["night"]), num(s["need"]), "none" if s["extra"] == 0 else s["extra"], usd(s["cost"])))
    return "\n".join(h)


def t_belt_unlocks():
    h = ["| Belt | Items/min | Relaxed unlock | Standard unlock | Challenging unlock |", "|---|---:|---:|---:|---:|"]
    for b in belts:
        std = int(b["unlock_standard_usd"])
        items = b["items_per_min"] or "not verified"
        if std == 0:
            h.append("| {} | {} | starter | starter | starter |".format(b["tier"], items))
        else:
            h.append("| {} | {} | {} | {} | {} |".format(b["tier"], items, usd(std // 2), usd(std), usd(std * 2)))
    notes = ["- {}: {}.".format(b["tier"], b["note"]) for b in belts if b["note"]]
    return "\n".join(h) + "\n\n" + "\n".join(notes)


def t_trunk():
    h = ["| Belt tier | Items/min | Modules per trunk | Refined: items/min | Glass: panels/min |", "|---|---:|---:|---:|---:|"]
    foot = []
    for r in trunk_rows():
        h.append("| {} | {} | {} | {} | {} |".format(r["tier"], r["items"], r["modules"], r["refined"], r["panels"]))
        if "est" in r:
            e, n, spare = r["est"]
            foot.append("- {}: if it really carries {} instead of {}, {} modules fit with {} dust/min spare.".format(r["tier"], e, r["items"], n, spare))
    return "\n".join(h) + ("\n\n" + "\n".join(foot) if foot else "")


def t_glance():
    h = ["| Module | Dust in | Output | Rated power | Cost (Standard) |", "|---|---:|---|---:|---:|"]
    for name in ["Refined module", "Glass module", "3 Refined modules", "3 Glass modules"]:
        b = B[name]
        h.append("| {} | {}/min | {} {}/min | {} kW | {} |".format(name, b["dust"], b["out"], UNIT_TEXT[b["unit"]], num(b["kw"]), usd(b["cost"])))
    return "\n".join(h)


TABLES = {
    "recipes": ("reference/recipes.md", "| Machine | Input per cycle", t_recipes, "data/recipes.csv"),
    "belt-unlocks": ("reference/belts.md", "| Belt | Items/min", t_belt_unlocks, "data/belts.csv"),
    "trunk-table": ("docs/04-scaling-trunk-and-upgrades.md", "| Belt tier |", t_trunk, "data/belts.csv and data/modules.csv"),
    "prices": ("docs/05-power-and-costs.md", "| Item | Standard price", t_prices, "data/prices-standard.csv"),
    "builds": ("docs/05-power-and-costs.md", "| Build | Machines", t_builds, "data/module-machines.csv, data/build-defs.csv"),
    "power": ("docs/05-power-and-costs.md", "| Build | Load with", t_power, "data/grid.csv, data/power-scenarios.csv"),
    "glance": ("README.md", "| Module | Dust in", t_glance, "data/build-defs.csv"),
}


def block(name):
    _, _, fn, src = TABLES[name]
    return "<!-- BEGIN:{n} (generated by scripts/build.py from {s}; do not edit) -->\n{t}\n<!-- END:{n} -->".format(n=name, s=src, t=fn())


# ---------- capacity checks (steady state, kg/min) ----------
def capacity_report():
    """Returns list of (module, machine, needed_kg, capacity_kg, utilisation). Flows follow the designs in docs/02 and docs/03."""
    cap = {k: int(v["max_kg_per_min"]) for k, v in recipes.items()}
    rep = []

    def add(mod, machine, need, count):
        c = cap[machine] * count
        rep.append((mod, machine, need, c, need / c))

    d = int(modules["refined"]["dust_in_per_min"])
    n = machines_in["refined"]
    add("refined", "Pressure Chamber", d / 2, n["Pressure Chamber"])
    add("refined", "Stone Press", d, n["Stone Press"])
    add("refined", "Crusher (gravel)", d, n["Crusher (gravel)"])
    add("refined", "Crusher (refined)", d, n["Crusher (refined)"])
    d = int(modules["glass_half"]["dust_in_per_min"])
    n = machines_in["glass_half"]
    panels = d / 3
    add("glass_half", "Pressure Chamber", d / 3 + panels, n["Pressure Chamber"])  # press sand + furnace sand
    add("glass_half", "Stone Press", 2 * panels, n["Stone Press"])
    add("glass_half", "Furnace", 2 * panels, n["Furnace"])
    add("glass_half", "Forming Press", 2 * panels, n["Forming Press"])
    d = int(modules["fullblock"]["dust_in_per_min"])
    n = machines_in["fullblock"]
    panels = d / 3
    add("fullblock", "Pressure Chamber", d / 3 + panels, n["Pressure Chamber"])
    add("fullblock", "Stone Press", 2 * panels, n["Stone Press"])
    add("fullblock", "Furnace", 2 * panels, n["Furnace"])
    add("fullblock", "Forming Press", 2 * panels, n["Forming Press"])
    return rep
