"""Generates the module overview SVGs from the data files, so the numbers in the pictures cannot drift."""
import os
from xml.sax.saxutils import escape

import model as m

COL = dict(dust="#6b7280", sand="#c08a1e", stone="#3b5bdb", gravel="#b4561f", refined="#1f9d6e",
           glass="#7c3aed", panel="#d6336c", ink="#1b2230", mute="#5b6475", bg="#fbfcfd", line="#d5dae3")
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h = w, h
        self.o = []
        self.title, self.desc = title, desc

    def add(self, s):
        self.o.append(s)

    def text(self, x, y, s, size=14, weight=400, fill=None, anchor="start"):
        self.add('<text x="{}" y="{}" font-size="{}" font-weight="{}" fill="{}" text-anchor="{}">{}</text>'.format(
            x, y, size, weight, fill or COL["ink"], anchor, escape(s)))

    def box(self, x, y, w, h, color, title, lines=(), fill="#ffffff", tsize=14):
        self.add('<rect x="{}" y="{}" width="{}" height="{}" rx="8" fill="{}" stroke="{}" stroke-width="2.2"/>'.format(x, y, w, h, fill, color))
        ty = y + 22
        self.text(x + w / 2, ty, title, tsize, 700, anchor="middle")
        for i, ln in enumerate(lines):
            self.text(x + w / 2, ty + 18 + i * 16, ln, 12, 400, COL["mute"], "middle")

    def node(self, cx, cy, label, w=44, h=30):
        self.add('<rect x="{}" y="{}" width="{}" height="{}" rx="6" fill="#eef1f6" stroke="#8b94a7" stroke-width="1.6"/>'.format(cx - w / 2, cy - h / 2, w, h))
        self.text(cx, cy + 4, label, 12, 700, anchor="middle")

    def belt(self, pts, color, label=None, lx=None, ly=None, anchor="middle", arrow=True):
        d = "M" + " L".join("{} {}".format(x, y) for x, y in pts)
        mk = ' marker-end="url(#ah-{})"'.format(color.strip("#")) if arrow else ""
        self.add('<path d="{}" fill="none" stroke="{}" stroke-width="4" stroke-linejoin="round"{}/>'.format(d, color, mk))
        if label:
            self.text(lx, ly, label, 12, 600, color, anchor)

    def render(self):
        defs = "".join('<marker id="ah-{c}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#{c}"/></marker>'.format(c=c.strip("#"))
                       for c in sorted({COL[k] for k in ("dust", "sand", "stone", "gravel", "refined", "glass", "panel")}))
        return ('<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{f}" role="img" aria-labelledby="t d">'
                '<title id="t">{t}</title><desc id="d">{d}</desc><defs>{defs}</defs>'
                '<rect x="1" y="1" width="{w1}" height="{h1}" rx="14" fill="{bg}" stroke="{ln}" stroke-width="2"/>{body}</svg>\n').format(
            w=self.w, h=self.h, w1=self.w - 2, h1=self.h - 2, f=FONT, t=escape(self.title), d=escape(self.desc), defs=defs, bg=COL["bg"], ln=COL["line"], body="".join(self.o))


def stats(s, y, items):
    x = 30
    for lab, val in items:
        s.add('<rect x="{}" y="{}" width="{}" height="46" rx="8" fill="#eef1f6"/>'.format(x, y, 200))
        s.text(x + 100, y + 20, val, 16, 700, anchor="middle")
        s.text(x + 100, y + 37, lab, 11, 400, COL["mute"], "middle")
        x += 212


def refined():
    b = m.B["Refined module"]
    n = m.machines_in["refined"]
    s = Svg(1000, 470, "Refined Stone module", "60 dust per minute goes through 2 Pressure Chambers, 3 Stone Presses, 3 gravel Crushers and 4 refined Crushers and gives 30 Refined Stone items per minute.")
    s.text(30, 38, "Refined Stone module", 22, 700)
    s.text(30, 60, "{} dust/min in  ->  {} Refined Stone items/min out ({} kg/min), every Press and Crusher at 100%".format(b["dust"], b["out"], b["out"] * 2), 13, 400, COL["mute"])
    # lanes
    s.belt([(30, 215), (100, 215)], COL["dust"], "dust {}/min".format(b["dust"]), 30, 200, "start")
    s.node(122, 215, "S2")
    s.belt([(144, 215), (160, 215), (160, 130), (350, 130)], COL["dust"], "dust 30/min", 215, 120)
    s.belt([(144, 215), (160, 215), (160, 330), (215, 330)], COL["dust"], "dust 30/min", 150, 300, "end")
    s.box(215, 290, 170, 80, COL["sand"], "Pressure Chamber x{}".format(n["Pressure Chamber"]), ["sand 30/min", "60% load: spare capacity"])
    s.belt([(385, 330), (440, 330), (440, 190)], COL["sand"], "sand 30/min", 450, 270, "start")
    s.box(350, 105, 190, 85, COL["stone"], "Stone Press x{}".format(n["Stone Press"]), ["dust + sand, 10 blocks/min each", "100% load"])
    s.belt([(540, 148), (585, 148)], COL["stone"], "30/min", 562, 172)
    s.box(585, 105, 170, 85, COL["gravel"], "Crusher x{}".format(n["Crusher (gravel)"]), ["gravel mode, 1 per Press", "100% load"])
    s.belt([(755, 148), (775, 148), (775, 250)], COL["gravel"], "gravel 60/min", 785, 205, "start")
    s.box(690, 250, 170, 85, COL["refined"], "Crusher x{}".format(n["Crusher (refined)"]), ["refined mode", "15 gravel/min each, 100%"])
    s.belt([(860, 292), (950, 292)], COL["refined"], None)
    s.text(905, 280, "{} items/min".format(b["out"]), 12, 700, COL["refined"], "middle")
    s.text(905, 312, "to selling", 11, 400, COL["mute"], "middle")
    s.text(905, 325, "intake", 11, 400, COL["mute"], "middle")
    s.text(30, 410, "Splitters: 5 x S2, 2 x S3.  Mergers: 2->1, 3->1, 4->1.  Dust belts to Presses 2 and 3 hop over sand belts.", 12, 400, COL["mute"])
    stats(s, 418, [("machines", "{} machines".format(b["n_machines"])), ("rated power", "{} kW".format(b["kw"])), ("cost, Standard", m.usd(b["cost"])), ("base value", "{}/min".format(m.usd(m.base_value_per_min("Refined module"))))])
    return s.render()


def glass():
    h = m.B["Glass half"]
    g = m.B["Glass module"]
    n = m.machines_in["glass_half"]
    s = Svg(1000, 640, "Glass Panel module", "60 dust per minute is split into two identical halves. Each half makes 10 Glass Panels per minute; the module makes 20.")
    s.text(30, 38, "Glass Panel module", 22, 700)
    s.text(30, 60, "{} dust/min in  ->  {} Glass Panels/min out. Two identical halves of {} dust/min.".format(g["dust"], g["out"], h["dust"]), 13, 400, COL["mute"])
    s.belt([(30, 300), (70, 300)], COL["dust"], "dust {}/min".format(g["dust"]), 30, 272, "start")
    s.node(92, 300, "S2")
    for i, y in enumerate((150, 410)):
        s.add('<rect x="130" y="{}" width="720" height="190" rx="12" fill="#f3f0ff" stroke="#cbbdf5" stroke-width="1.5"/>'.format(y - 25))
        s.text(145, y - 6, "Half {} - {} dust/min -> {} panels/min".format("AB"[i], h["dust"], h["out"]), 13, 700, COL["glass"])
        cy = y + 40
        s.belt([(92 + 22, 300), (112, 300), (112, cy), (150, cy)], COL["dust"], "dust 30", 106, cy - 16, "end")
        s.node(172, cy, "S3", 38, 36)
        s.belt([(191, cy), (215, cy)], COL["dust"])
        s.box(215, cy - 38, 130, 76, COL["sand"], "Chamber x{}".format(n["Pressure Chamber"]), ["dust to sand", "40% load"], tsize=13)
        s.belt([(345, cy), (375, cy)], COL["sand"])
        s.box(375, cy - 38, 120, 76, COL["stone"], "Press x{}".format(n["Stone Press"]), ["10 blocks/min", "100% load"], tsize=13)
        s.belt([(495, cy), (525, cy)], COL["stone"])
        s.box(525, cy - 38, 120, 76, COL["glass"], "Furnace x{}".format(n["Furnace"]), ["stone 2 : sand 1 (kg)", "83% load"], tsize=13)
        s.belt([(645, cy), (675, cy)], COL["glass"])
        s.box(675, cy - 38, 130, 76, COL["panel"], "Forming x{}".format(n["Forming Press"]), ["3.3 glass/min each", "83% load"], tsize=13)
        s.belt([(805, cy), (835, cy)], COL["panel"])
        # sand to furnace (below)
        s.add('<path d="M280 {a} L280 {b} L585 {b} L585 {a2}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#ah-{cc})"/>'.format(a=cy + 38, b=cy + 62, a2=cy + 38, c=COL["sand"], cc=COL["sand"].strip("#")))
        s.text(432, cy + 58, "sand to Furnaces too", 11, 600, COL["sand"], "middle")
    s.node(868, 300, "2->1", 50, 30)
    s.belt([(850, 190), (868, 190), (868, 285)], COL["panel"])
    s.belt([(850, 450), (868, 450), (868, 315)], COL["panel"])
    s.belt([(893, 300), (960, 300)], COL["panel"])
    s.text(930, 285, "{} panels/min".format(g["out"]), 12, 700, COL["panel"], "middle")
    s.text(930, 322, "to research", 11, 400, COL["mute"], "middle")
    s.text(930, 335, "silo", 11, 400, COL["mute"], "middle")
    s.text(30, 590, "Output is set by dust, not machine speed: a panel costs 3 dust, so 60 dust/min gives 20 panels/min. Furnaces and Forming Presses at 83% are spare capacity.", 12, 400, COL["mute"])
    stats(s, 598, [("machines", "{} machines".format(g["n_machines"])), ("rated power", "{} kW".format(g["kw"])), ("cost, Standard", m.usd(g["cost"])), ("base value", "{}/min".format(m.usd(m.base_value_per_min("Glass module"))))])
    s.h = 660
    return s.render().replace('viewBox="0 0 1000 640" width="1000" height="640"', 'viewBox="0 0 1000 660" width="1000" height="660"').replace('height="638"', 'height="658"')


def trunk_row(s, y0, title, mod_name, mod_title, lines, color, out_label, out_unit, big_build, big_value):
    s.text(30, y0 + 22, title, 17, 700)
    ty = y0 + 78
    s.belt([(30, ty), (140, ty)], COL["dust"], "Mk 5 dust trunk 180/min", 30, ty - 24, "start")
    cx = [160, 400, 640]
    s.node(cx[0], ty, "S2")
    s.belt([(cx[0] + 22, ty), (cx[1] - 22, ty)], COL["dust"], "120", (cx[0] + cx[1]) / 2, ty - 8)
    s.node(cx[1], ty, "S2")
    s.belt([(cx[1] + 22, ty), (cx[2], ty), (cx[2], y0 + 130)], COL["dust"], "120", (cx[1] + cx[2]) / 2, ty - 8)
    for i, x in enumerate(cx):
        if i < 2:
            s.belt([(x, ty + 15), (x, y0 + 130)], COL["dust"], "60", x + 12, ty + 44, "start")
        s.box(x - 100, y0 + 130, 200, 96, color, "{} {}".format(mod_title, i + 1) + (" (last)" if i == 2 else ""), lines)
        s.belt([(x, y0 + 226), (x, y0 + 262)], color)
    s.add('<path d="M{} {} L{} {}" stroke="{}" stroke-width="4" fill="none" marker-end="url(#ah-{})"/>'.format(cx[0], y0 + 262, 780, y0 + 262, color, color.strip("#")))
    s.text(775, y0 + 284, out_label, 12, 700, color, "end")
    s.add('<rect x="790" y="{}" width="180" height="116" rx="10" fill="#eef1f6"/>'.format(y0 + 205))
    s.text(880, y0 + 232, out_unit, 14, 700, anchor="middle")
    s.text(880, y0 + 254, big_build["power"], 12, 400, COL["mute"], "middle")
    s.text(880, y0 + 272, big_build["cost"], 12, 400, COL["mute"], "middle")
    s.text(880, y0 + 296, big_value, 12, 700, color, "middle")


def trunk():
    r = m.B["3 Refined modules"]
    g = m.B["3 Glass modules"]
    rv = m.base_value_per_min("3 Refined modules")
    gv = m.base_value_per_min("3 Glass modules")
    s = Svg(1000, 760, "Three modules on one Mk 5 trunk", "A Mk 5 belt carries 180 dust per minute. A chain of two S2 dividers feeds three 60 dust per minute modules. Three Refined modules make 90 items per minute, three Glass modules make 60 panels per minute.")
    s.text(30, 38, "Three modules on one Mk 5 trunk", 22, 700)
    s.text(30, 60, "A Mk 5 belt (180 items/min) feeds exactly three 60 dust/min modules through a chain of two S2 dividers.", 13, 400, COL["mute"])
    trunk_row(s, 70, "Refined Stone trunk", "refined", "Refined module", ["60 dust -> 30 items/min", "{} machines".format(m.B["Refined module"]["n_machines"])], COL["refined"],
              "{} Refined Stone items/min".format(r["out"]), "{} items/min".format(r["out"]),
              dict(power="{} kW".format(m.num(r["kw"])), cost="{} Standard".format(m.usd(r["cost"]))), "{}/min base".format(m.usd(rv)))
    s.add('<line x1="30" y1="395" x2="970" y2="395" stroke="{}" stroke-width="1.5" stroke-dasharray="6 6"/>'.format(COL["line"]))
    trunk_row(s, 410, "Glass Panel trunk", "glass", "Glass module", ["60 dust -> 20 panels/min", "{} machines".format(m.B["Glass module"]["n_machines"])], COL["panel"],
              "{} Glass Panels/min".format(g["out"]), "{} panels/min".format(g["out"]),
              dict(power="{} kW".format(m.num(g["kw"])), cost="{} Standard".format(m.usd(g["cost"]))), "{}/min base".format(m.usd(gv)))
    s.text(30, 740, "Mix freely on one trunk, but keep Refined and glass on separate collector belts and put a Refined module last, so spare dust is never stranded.", 12, 400, COL["mute"])
    return s.render()


def write_all():
    out = os.path.join(m.ROOT, "images")
    os.makedirs(out, exist_ok=True)
    files = {"refined-module.svg": refined(), "glass-module.svg": glass(), "mk5-trunk.svg": trunk()}
    for n, c in files.items():
        yield os.path.join(out, n), c
