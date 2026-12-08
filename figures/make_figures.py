#!/usr/bin/env python3
"""Generate the SVG figures for The "Pro Enough" Guide to First Aid.

Run from the repository root (needs matplotlib for the vitals chart):
    uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
"""
from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parent

INK = "#0f172a"
MUTED = "#475569"
BORDER = "#cbd5e1"
SURFACE = "#f8fafc"
WHITE = "#ffffff"
BLUE = "#2563eb"
BLUE_SOFT = "#eff6ff"
RED = "#dc2626"
RED_SOFT = "#fef2f2"
GREEN = "#16a34a"
GREEN_SOFT = "#f0fdf4"
AMBER = "#d97706"
AMBER_SOFT = "#fffbeb"
SKIN = "#f5d0b5"
SKIN_DARK = "#e0a98a"

FONT = "font-family=\"Helvetica, Arial, sans-serif\""


def svg(width: int, height: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img">\n'
        '  <defs>\n'
        '    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" '
        'markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{INK}"/></marker>\n'
        '  </defs>\n'
        f'  <rect x="0" y="0" width="{width}" height="{height}" fill="{WHITE}"/>\n'
        f"{body}\n</svg>\n"
    )


def text(x, y, s, size=14, color=INK, anchor="start", weight="normal"):
    return (f'<text x="{x}" y="{y}" {FONT} font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def save(name: str, content: str) -> None:
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- fig 1
def fig_cpr_numbers() -> None:
    cols = [
        ("Adult / teen", BLUE, BLUE_SOFT, ["Two hands, lower half", "of the breastbone"],
         "2 to 2.4 in", "(5 to 6 cm)", "30 : 2", "or hands-only", 1.0),
        ("Child", GREEN, GREEN_SOFT, ["One or two hands,", "lower half of breastbone"],
         "about 2 in", "(5 cm), 1/3 of chest", "30 : 2", "one rescuer", 0.8),
        ("Infant", AMBER, AMBER_SOFT, ["Heel of one hand, or", "two thumbs encircling"],
         "about 1.5 in", "(4 cm), 1/3 of chest", "30 : 2", "mouth over mouth + nose", 0.55),
    ]
    w, h = 780, 430
    body = []
    colw = 240
    for i, (title, c, soft, hands, d1, d2, ratio, rnote, scale) in enumerate(cols):
        x0 = 20 + i * (colw + 10)
        body.append(f'<rect x="{x0}" y="15" width="{colw}" height="400" rx="10" '
                    f'fill="{soft}" stroke="{c}" stroke-width="2"/>')
        body.append(text(x0 + colw / 2, 45, title, 20, c, "middle", "bold"))
        # chest outline and compression bar
        cx = x0 + colw / 2
        rw = 90 * scale
        rh = 55 * scale
        cy = 115
        body.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rw}" ry="{rh}" fill="{WHITE}" '
                    f'stroke="{MUTED}" stroke-width="1.5"/>')
        body.append(f'<line x1="{cx}" y1="{cy - rh}" x2="{cx}" y2="{cy - rh / 3}" '
                    f'stroke="{c}" stroke-width="4" marker-end="url(#arr)"/>')
        body.append(f'<line x1="{cx - rw}" y1="{cy - rh / 3}" x2="{cx + rw}" y2="{cy - rh / 3}" '
                    f'stroke="{c}" stroke-dasharray="4 3" stroke-width="1.5"/>')
        body.append(text(cx, 195, "Hands", 13, MUTED, "middle", "bold"))
        body.append(text(cx, 214, hands[0], 14, INK, "middle"))
        body.append(text(cx, 232, hands[1], 14, INK, "middle"))
        body.append(text(cx, 265, "Depth", 13, MUTED, "middle", "bold"))
        body.append(text(cx, 286, d1, 18, INK, "middle", "bold"))
        body.append(text(cx, 305, d2, 13, INK, "middle"))
        body.append(text(cx, 335, "Rate", 13, MUTED, "middle", "bold"))
        body.append(text(cx, 355, "100 to 120 / min", 16, INK, "middle", "bold"))
        body.append(text(cx, 383, "Compressions : breaths", 12, MUTED, "middle", "bold"))
        body.append(text(cx, 402, f"{ratio}  ({rnote})", 13, INK, "middle"))
    save("fig01_cpr_numbers.svg", svg(w, h, "\n".join(body)))


# ---------------------------------------------------------------- fig 2
def limb(x, y, length, width, joint_frac, label):
    """Horizontal limb from the body (left) outward (right)."""
    parts = [
        f'<rect x="{x}" y="{y}" width="{length}" height="{width}" rx="{width / 2}" '
        f'fill="{SKIN}" stroke="{SKIN_DARK}" stroke-width="2"/>',
    ]
    jx = x + length * joint_frac
    parts.append(f'<circle cx="{jx}" cy="{y + width / 2}" r="{width * 0.42}" fill="none" '
                 f'stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    parts.append(text(jx, y + width + 20, label, 13, MUTED, "middle"))
    return parts, jx


def tq(x, y, width, color=BLUE):
    return [
        f'<rect x="{x - 9}" y="{y - 6}" width="18" height="{width + 12}" rx="3" fill="{color}"/>',
        f'<rect x="{x - 22}" y="{y - 14}" width="44" height="8" rx="3" fill="{INK}"/>',
    ]


def wound(x, y):
    return [f'<ellipse cx="{x}" cy="{y}" rx="13" ry="7" fill="{RED}"/>']


def fig_tourniquet() -> None:
    w, h = 780, 360
    body = []
    body.append(text(20, 30, "Arm", 18, INK, "start", "bold"))
    parts, jx = limb(40, 50, 640, 46, 0.45, "elbow: never here")
    body += parts
    body += wound(jx + 130, 73)
    body += tq(jx + 75, 50, 46)
    body.append(f'<line x1="{jx + 75}" y1="125" x2="{jx + 130}" y2="125" stroke="{INK}" '
                f'stroke-width="1.5" marker-start="url(#arr)" marker-end="url(#arr)"/>')
    body.append(text(jx + 102, 145, "2 to 3 in", 13, INK, "middle"))
    body.append(text(jx + 135, 40, "wound below the elbow", 13, RED))

    body.append(text(20, 195, "Leg", 18, INK, "start", "bold"))
    parts, jx2 = limb(40, 215, 640, 62, 0.5, "knee: never here")
    body += parts
    body += wound(jx2 - 120, 246)
    body += tq(jx2 - 185, 215, 62)
    body.append(f'<line x1="{jx2 - 185}" y1="300" x2="{jx2 - 120}" y2="300" stroke="{INK}" '
                f'stroke-width="1.5" marker-start="url(#arr)" marker-end="url(#arr)"/>')
    body.append(text(jx2 - 152, 320, "2 to 3 in", 13, INK, "middle"))
    body.append(text(jx2 - 140, 205, "wound on the thigh", 13, RED))
    body += tq(95, 215, 62, GREEN)
    body.append(text(70, 345, "Can't find the source? Go high on the limb (green).", 14, GREEN))
    body.append(text(760, 345, "body is to the left", 12, MUTED, "end"))
    save("fig02_tourniquet_placement.svg", svg(w, h, "\n".join(body)))


# ---------------------------------------------------------------- fig 3
def fig_burn_depth() -> None:
    w, h = 780, 340
    body = []
    x0, x1 = 30, 750
    layers = [("Epidermis", 60, 40, "#fde2cf"), ("Dermis", 100, 90, "#f7c3a3"),
              ("Fat and deeper tissue", 190, 110, "#fbe7a1")]
    for name, y, hh, col in layers:
        body.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{hh}" fill="{col}" '
                    f'stroke="{BORDER}"/>')
        body.append(text(x1 - 8, y + 22, name, 13, MUTED, "end"))
    # depth = how far the wedge reaches below the skin surface (y=60); a quadratic
    # Bezier apex reaches halfway to its control point, so the control sits at 2x.
    cols = [(150, 30, "Superficial", "red, painful, no blisters", "usually heals on its own"),
            (390, 95, "Partial-thickness", "blisters, wet, very painful", "care if bigger than palm"),
            (620, 185, "Full-thickness", "white, leathery or charred", "always needs medical care")]
    for cx, depth, name, look, care in cols:
        body.append(f'<path d="M {cx - 60} 60 Q {cx} {60 + 2 * depth} {cx + 60} 60 Z" '
                    f'fill="{RED}" fill-opacity="0.55" stroke="{RED}" stroke-width="2"/>')
        body.append(text(cx, 30, name, 16, INK, "middle", "bold"))
        body.append(text(cx, 48, look, 12, MUTED, "middle"))
        body.append(text(cx, 325, care, 13, RED if "always" in care else INK, "middle"))
    save("fig03_burn_depth.svg", svg(w, h, "\n".join(body)))


# ---------------------------------------------------------------- fig 4
def fig_hypothermia() -> None:
    w, h = 780, 400
    rows = [
        ("Cold stress", "35 to 37 °C", "95 to 98.6 °F", "Alert, maybe shivering",
         "Out of the cold, dry layers, food", "#dbeafe"),
        ("Mild", "32 to 35 °C", "90 to 95 °F", "Shivering, clumsy, 'umbles'",
         "Wrap, warm sweet drinks, heat packs", "#bfdbfe"),
        ("Moderate", "28 to 32 °C", "82 to 90 °F", "Confused, drowsy, shivering may stop",
         "911, gentle handling, wrap, no bath", "#93c5fd"),
        ("Severe", "below 28 °C", "below 82 °F", "Unresponsive, may look lifeless",
         "911, wrap, CPR if not breathing", "#60a5fa"),
    ]
    body = [text(30, 30, "Stage", 13, MUTED, "start", "bold"),
            text(180, 30, "Core temperature", 13, MUTED, "start", "bold"),
            text(340, 30, "What you see", 13, MUTED, "start", "bold"),
            text(560, 30, "What you do", 13, MUTED, "start", "bold")]
    for i, (stage, c, f, see, do, col) in enumerate(rows):
        y = 45 + i * 85
        body.append(f'<rect x="20" y="{y}" width="740" height="78" rx="8" fill="{col}"/>')
        body.append(text(30, y + 45, stage, 18, INK, "start", "bold"))
        body.append(text(180, y + 35, c, 15, INK))
        body.append(text(180, y + 56, f, 13, MUTED))
        words = see.split(", ")
        body.append(text(340, y + 35, words[0] + ("," if len(words) > 1 else ""), 14, INK))
        if len(words) > 1:
            body.append(text(340, y + 56, ", ".join(words[1:]), 14, INK))
        parts = do.split(", ")
        body.append(text(560, y + 35, ", ".join(parts[:2]), 13, INK))
        if len(parts) > 2:
            body.append(text(560, y + 56, ", ".join(parts[2:]), 13, INK))
    body.append(text(390, 392, "Colder is darker. Any confusion or drowsiness means call 911.",
                     13, RED, "middle", "bold"))
    save("fig04_hypothermia_stages.svg", svg(w, h, "\n".join(body)))


# ---------------------------------------------------------------- fig 5
def fig_vitals() -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"svg.fonttype": "none", "font.size": 11,
                         "font.family": "sans-serif"})
    t = ["9:44", "9:50", "9:58", "10:06", "10:14", "10:22", "10:30"]
    minutes = [4, 10, 18, 26, 34, 42, 50]
    hr = [124, 128, 118, 112, 108, 106, 104]
    rr = [24, 24, 22, 20, 20, 18, 18]
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.plot(minutes, hr, "-o", color=RED, lw=2, label="Heart rate (beats/min)")
    ax.plot(minutes, rr, "-s", color=BLUE, lw=2, label="Breathing (breaths/min)")
    for m, v in zip(minutes, hr):
        ax.annotate(str(v), (m, v), textcoords="offset points", xytext=(0, 7),
                    ha="center", fontsize=10, color=RED)
    ax.axvline(2, color=GREEN, ls="--", lw=1.5)
    ax.text(2.6, 70, "tourniquet\n9:42", color=GREEN, fontsize=10)
    ax.set_xticks(minutes)
    ax.set_xticklabels(t)
    ax.set_ylim(0, 145)
    ax.set_xlim(0, 54)
    ax.set_xlabel("Time (Sunday morning)")
    ax.set_ylabel("per minute")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.42), frameon=False, fontsize=10)
    ax.text(18, 132, "Alert and oriented at every check", fontsize=10, color=INK)
    fig.tight_layout()
    fig.savefig(OUT / "fig05_vitals_trend.svg", format="svg")
    plt.close(fig)
    print("wrote fig05_vitals_trend.svg")


# ---------------------------------------------------------------- fig 6
def fig_soap() -> None:
    w, h = 780, 520
    sections = [
        ("S", "Subjective", BLUE, [
            "Luis, 24, male. Fell about 8 ft from rocks onto a broken branch, 09:40.",
            "Complains of right thigh pain and feeling cold. No neck or back pain.",
            "No allergies, no meds, no medical history. Ate 08:00. Event: slipped on loose slab.",
        ]),
        ("O", "Objective", GREEN, [
            "Deep wound inner right thigh, bright red spurting blood. Bump back of head.",
            "Tender left wrist, no deformity. Moves all limbs; CSM normal in left foot and both hands.",
            "09:50  AVPU A, HR 128, RR 24, pale, cool, sweaty.   10:30  A, HR 104, RR 18, pale, warm.",
        ]),
        ("A", "Assessment", AMBER, [
            "1. Life-threatening bleeding, right thigh: controlled by tourniquet.",
            "2. Possible shock (improving).   3. Cold.   4. Possible left wrist injury.",
        ]),
        ("P", "Plan", RED, [
            "Tourniquet high right thigh 09:42: do NOT loosen. Flat on pad, bag, foil, hat.",
            "Vitals every 5 to 10 min. Nothing by mouth. 911 via satellite SOS 09:46.",
            "Runners to trailhead 09:55. Watch: bleeding through, rising pulse, drowsiness.",
        ]),
    ]
    body = [f'<rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="10" fill="{SURFACE}" '
            f'stroke="{BORDER}" stroke-width="2"/>',
            text(30, 42, "SOAP note: Hollow Pine Lake, campsite 7, Sunday", 18, INK, "start", "bold")]
    y = 60
    for letter, name, col, lines in sections:
        hh = 30 + 20 * len(lines)
        body.append(f'<rect x="25" y="{y}" width="{w - 50}" height="{hh}" rx="6" fill="{WHITE}" '
                    f'stroke="{col}" stroke-width="2"/>')
        body.append(f'<rect x="25" y="{y}" width="44" height="{hh}" rx="6" fill="{col}"/>')
        body.append(text(47, y + hh / 2 + 9, letter, 26, WHITE, "middle", "bold"))
        body.append(text(82, y + 22, name, 14, col, "start", "bold"))
        for i, ln in enumerate(lines):
            body.append(text(82, y + 42 + 20 * i, ln, 13, INK))
        y += hh + 12
    body.append(text(30, h - 22, "Written by: Maya.  Handed to EMS 10:31.", 13, MUTED))
    save("fig06_soap_note.svg", svg(w, h, "\n".join(body)))


# ---------------------------------------------------------------- fig 7
def fig_kits() -> None:
    # Mirrors the §33 checklist table: core = "Yes" in all three kits.
    w, h = 780, 450
    core = ["Gloves", "Pocket mask", "Tourniquet", "Packing gauze", "Pressure bandage",
            "Dressings + tape", "Blister care", "Shears", "Tweezers / tick tool",
            "Malleable splint", "Naloxone", "Glucose tabs", "Personal meds",
            "Headlamp", "Medical info card"]
    kits = [
        ("Home", BLUE, BLUE_SOFT, ["Irrigation syringe", "Instant cold pack",
                                    "OTC meds (labels)", "Chest seal (optional)"]),
        ("Car", GREEN, GREEN_SOFT, ["Emergency blanket", "Instant cold pack",
                                     "Notebook + pencil", "Chest seal (optional)"]),
        ("Day pack", AMBER, AMBER_SOFT, ["Emergency blanket", "Irrigation syringe",
                                          "OTC meds (labels)", "SOAP forms + pencil",
                                          "Chest seal (optional)"]),
    ]
    body = [f'<rect x="20" y="15" width="740" height="175" rx="10" fill="{RED_SOFT}" '
            f'stroke="{RED}" stroke-width="2"/>',
            text(390, 42, "Core in every kit", 17, RED, "middle", "bold")]
    for i, item in enumerate(core):
        bx = 45 + (i % 4) * 180
        cy = 75 + (i // 4) * 32
        body.append(f'<rect x="{bx}" y="{cy - 18}" width="160" height="26" rx="5" '
                    f'fill="{WHITE}" stroke="{RED}"/>')
        body.append(text(bx + 80, cy, item, 13, INK, "middle"))
    for k, (name, col, soft, items) in enumerate(kits):
        x0 = 20 + k * 250
        body.append(f'<rect x="{x0}" y="205" width="240" height="230" rx="10" fill="{soft}" '
                    f'stroke="{col}" stroke-width="2"/>')
        body.append(text(x0 + 120, 233, name + " adds", 17, col, "middle", "bold"))
        for i, item in enumerate(items):
            yy = 268 + i * 33
            body.append(f'<rect x="{x0 + 20}" y="{yy - 18}" width="200" height="26" rx="5" '
                        f'fill="{WHITE}" stroke="{col}"/>')
            body.append(text(x0 + 120, yy, item, 13, INK, "middle"))
    save("fig07_kit_layout.svg", svg(w, h, "\n".join(body)))


if __name__ == "__main__":
    fig_cpr_numbers()
    fig_tourniquet()
    fig_burn_depth()
    fig_hypothermia()
    fig_vitals()
    fig_soap()
    fig_kits()
