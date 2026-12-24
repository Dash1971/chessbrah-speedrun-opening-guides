#!/usr/bin/env python3
"""Render the GitHub figures and offline game explorer using only the standard library."""

import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "guides/assets/speedrun-results"
DATA = ROOT / "sources/speedrun-results.csv"
POLISH = "Polish / Orangutan"
TEAL, RED, GOLD = "#14796d", "#cc493e", "#e1a233"
DARK, INK, GRAY, PAPER = "#102e32", "#123337", "#455f60", "#fbf9f2"


def read_data():
    runs, links = defaultdict(list), set()
    with DATA.open(encoding="utf-8", newline="") as stream:
        for g in csv.DictReader(stream):
            games = runs[g["collection"]]
            assert int(g["game"]) == len(games) + 1
            assert (
                g["side"] in ("White", "Black")
                and g["outcome"] in "WLD"
                and len(g["outcome"]) == 1
            )
            assert g["clock"] in ("3+0", "5+0") and 0 < int(g["rating"]) < 4000
            assert re.fullmatch(r"https://lichess.org/study/\w{8}/\w{8}", g["chapter"])
            assert bool(g["loss_record"]) == (g["outcome"] == "L")
            assert g["chapter"] not in links
            links.add(g["chapter"])
            games.append(g)
    records = [
        g["loss_record"]
        for games in runs.values()
        for g in games
        if g["outcome"] == "L"
    ]
    assert len(set(records)) == len(records)
    assert all(
        re.fullmatch(r"https://www\.chess\.com/game/live/\d+", url) for url in records
    )
    audit = json.loads((ROOT / "sources/speedrun-fair-play.json").read_text())
    assert set(audit["collections"]) == set(runs)
    total = Counter(g["outcome"] for games in runs.values() for g in games)
    assert total == Counter(W=3091, L=294, D=114) and len(runs) == 21
    for name, games in runs.items():
        assert (
            len({g["runner"] for g in games}) == len({g["clock"] for g in games}) == 1
        )
        c = audit["collections"][name]
        assert 0 <= c["accounts"] <= c["opponents"]
        assert c["accounts"] <= c["losses"] <= sum(g["outcome"] == "L" for g in games)
    assert sum(c["losses"] for c in audit["collections"].values()) == audit["losses"]
    assert (
        sum(c["accounts"] for c in audit["collections"].values())
        == audit["status_counts"]["closed:fair_play_violations"]
    )
    assert (
        sum(c["opponents"] for c in audit["collections"].values()) == audit["accounts"]
    )
    assert sum(audit["status_counts"].values()) == audit["accounts"]
    assert audit["status_counts"]["closed:fair_play_violations"] <= audit["losses"]
    assert all(g["outcome"] == "W" for g in runs[POLISH][:132])
    assert [
        (i + 1, g["outcome"]) for i, g in enumerate(runs[POLISH]) if g["outcome"] != "W"
    ] == [(133, "D"), (149, "L"), (155, "L"), (156, "L"), (161, "D")]
    return runs, audit


class Figure:
    def __init__(self, height, title, description):
        self.parts = [
            (
                f'<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="{height}" '
                f'viewBox="0 0 1160 {height}" role="img" aria-labelledby="title desc">'
            ),
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            (
                "<style>text{font-family:Arial,Helvetica,sans-serif;font-variant-numeric:tabular-nums}"
                '.book{font-family:Georgia,"Times New Roman",serif}</style>'
            ),
        ]
        self.box(0, 0, 1160, height, PAPER)

    def add(self, tag):
        self.parts.append(tag)

    def box(self, x, y, width, height, color):
        self.add(
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}" fill="{color}"/>'
        )

    def text(
        self,
        x,
        y,
        s,
        size=20,
        color=INK,
        bold=False,
        align="start",
        serif=False,
        tracking=0,
    ):
        self.add(
            f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{color}" '
            f'font-weight="{700 if bold else 400}" letter-spacing="{tracking}" '
            f'class="{"book" if serif else "sans"}">{escape(str(s))}</text>'
        )

    def render(self):
        svg = "\n".join(self.parts + ["</svg>", ""])
        ElementTree.fromstring(svg)
        return svg


def pct(wins, n):
    return f"{100 * wins / n:.1f}%"


def summary(games):
    counts = Counter(g["outcome"] for g in games)
    return [
        len(games),
        counts["W"],
        counts["L"],
        counts["D"],
        pct(counts["W"], len(games)),
    ]


def king():
    # Original split-tone chess king.
    return (
        '<path d="M73 0h14v18h17v13H87v19H73V31H56V18h17Z" fill="#efb959"/>'
        '<path d="M80 42C63 42 54 62 54 78C16 46 -8 83 9 112L32 149H128L151 112C168 83 144 46 106 78C106 62 97 42 80 42Z" fill="#f7edce"/>'
        '<path d="M80 42C97 42 106 62 106 78C144 46 168 83 151 112L128 149H80Z" fill="#e8b359"/>'
        '<path d="M32 139Q80 122 128 139M54 76L68 117M106 76L92 117" fill="none" stroke="#102e32" stroke-width="6"/>'
        '<path d="M31 157H129L141 178H19Z" fill="#f7edce"/>'
    )


def scoreboard(runs, audit, *, summary_only=False):
    all_games = [g for games in runs.values() for g in games]
    s = Figure(
        233 if summary_only else 511 + 53 * len(runs),
        "Chessbrah Visual Report",
        "Overall wins, losses, draws and win rate across all collections."
        if summary_only
        else "Wins, losses, draws, rating ranges and win rates. The full table follows in the report.",
    )
    t, b = s.text, s.box
    b(0, 0, 1160, 233, DARK)
    for row in range(4):
        for col in range(5):
            if (row + col) % 2 == 0:
                b(865 + col * 59, row * 59, 59, min(59, 233 - row * 59), "#1b4143")
    s.add('<g transform="translate(928 24)">' + king() + "</g>")
    t(42, 40, "CHESSBRAH    /    VISUAL REPORT", 16, "#9ee2ca", True, tracking=2)
    t(790, 40, "2021 – 2026", 16, "#9ee2ca", True, "end", tracking=2)
    t(
        40,
        109,
        f"{len(all_games):,} games in {len(runs)} collections",
        55,
        PAPER,
        True,
        serif=True,
    )
    _, w, loss_count, d, rate = summary(all_games)
    for x, num, label, color in [
        (44, w, "WINS", "#83e1c2"),
        (251, loss_count, "LOSSES", "#ff9c84"),
        (438, d, "DRAWS", "#f4c46a"),
        (630, rate, "WIN RATE", PAPER),
    ]:
        t(x, 177, f"{num:,}" if isinstance(num, int) else num, 42, color, True)
        t(x, 206, label, 15, PAPER, True, tracking=2)
    if summary_only:
        return s.render()
    for x, label in [
        (42, "COLLECTION"),
        (332, "CLOCK"),
        (502, "RATING"),
        (600, "GAMES"),
        (677, "W"),
        (737, "L"),
        (797, "D"),
        (1035, "WIN %"),
        (1118, "FP*"),
    ]:
        t(x, 276, label, 16, GRAY, True, "start" if x == 42 else "end", tracking=1)
    b(40, 294, 1080, 2, INK)

    def row(y, name, games, group=None):
        total = group is not None
        n, w, losses, d, rate = summary(games)
        ratings = [int(g["rating"]) for g in games]
        if total:
            b(0, y, 1160, 55, "#dfebe3")
        else:
            b(40, y + 52, 1080, 1, "#d8dcd3")
        t(42, y + 34, name, 21, INK, True)
        if not total:
            t(332, y + 34, games[0]["clock"], 19, GRAY, False, "end")
            t(502, y + 34, f"{min(ratings):,}–{max(ratings):,}", 19, GRAY, False, "end")
        for x, v in [(600, n), (677, w), (737, losses), (797, d)]:
            t(x, y + 34, f"{v:,}", 21, INK, total, "end")
        x = 823
        for count, color in [(w, TEAL), (losses, RED), (d, GOLD)]:
            width = 122 * count / n
            if count:
                b(x, y + 19, width, 16, color)
            x += width
        t(1035, y + 34, rate, 22, TEAL, True, "end")
        fp = sum(
            audit["collections"][k]["accounts"] for k in (group if total else [name])
        )
        t(1118, y + 34, fp, 20, INK, bool(fp), "end")

    y = 296
    for habits, label in [(False, "Opening collections"), (True, "Building Habits")]:
        names = [k for k in runs if k.startswith("Building") == habits]
        names.sort(key=lambda k: -summary(runs[k])[1] / len(runs[k]))
        for name in names:
            row(y, name, runs[name])
            y += 53
        row(y, label, [g for k in names for g in runs[k]], group=names)
        y += 55
    t(
        42,
        y + 38,
        f"* FP counts accounts closed for fair-play violations. {audit['losses']} of {loss_count} losses were to these {audit['status_counts']['closed:fair_play_violations']} accounts.",
        19,
        INK,
        True,
    )
    t(
        42,
        y + 72,
        f"Checked {audit['checked']}. A closure alone cannot show whether a particular game was affected.",
        18,
        GRAY,
    )
    return s.render()


def polish(games):
    s = Figure(
        514,
        "Polish Opening rating history",
        "132 consecutive wins, then a draw in game 133. The account reached 2,700 in game 183.",
    )
    t, b = s.text, s.box
    t(
        42,
        44,
        "POLISH OPENING    /    AMAN HAMBLETON    /    3+0",
        16,
        TEAL,
        True,
        tracking=2,
    )
    t(40, 102, "132 straight wins before the first draw", 45, INK, True, serif=True)
    t(
        42,
        142,
        "The first loss came 16 games later. All three losses fell between games 149 and 156.",
        21,
        GRAY,
    )

    def x(i):
        return 110 + 978 * (i - 1) / 182

    def y(v):
        return 434 - 0.098 * (v - 300)

    for val in [500, 1000, 1500, 2000, 2500]:
        b(108, y(val), 984, 1, "#d4d9ce")
        t(93, round(y(val)) + 6, f"{val:,}", 17, GRAY, False, "end")
    pts = [(x(i), y(int(g["rating"]))) for i, g in enumerate(games, 1)]
    line = "M" + " L".join(f"{a:.2f} {b:.2f}" for a, b in pts)
    s.add(
        f'<path d="{line} L1088 443H110Z" fill="#d8eae1"/><path d="{line}" fill="none" stroke="{TEAL}" stroke-width="4"/>'
    )
    for i, (g, (a, c)) in enumerate(zip(games, pts), 1):
        a, c = round(a), round(c)
        if g["outcome"] == "D":
            s.add(
                f'<path d="M{a} {c - 10}l10 10-10 10-10-10Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'
            )
        if g["outcome"] == "L":
            s.add(
                f'<circle cx="{a}" cy="{c}" r="5.5" fill="{RED}" stroke="white" stroke-width="1.5"/>'
            )
    t(1098, 180, "2,700", 22, TEAL, True, "end")
    t(758, 216, "Game 133", 19, INK, True, "end")
    t(758, 239, "408 moves", 18, GRAY, False, "end")
    s.add(
        '<path d="M770 220H796L812 240" fill="none" stroke="#506361" stroke-width="1.5"/>'
    )
    t(240, 269, "1,267 to 417", 18, INK, True)
    t(240, 292, "Games 20–21", 17, GRAY)
    s.add(
        '<path d="M230 283H213V332" fill="none" stroke="#506361" stroke-width="1.5"/>'
    )
    t(132, 429, 330, 18, TEAL, True)
    for i in [1, 30, 60, 90, 120, 150, 183]:
        t(round(x(i)), 476, i, 18, GRAY, False, "middle")
    t(43, 476, "Game", 17, GRAY, True)
    for x0, label, col in [(170, "Win", TEAL), (264, "Loss", RED), (371, "Draw", GOLD)]:
        b(x0, 187, 14, 14, col)
        t(x0 + 22, 201, label, 18, INK, True)
    return s.render()


def markdown(runs, audit):
    rows = [
        "| Collection | Clock | Rating | Games | W | L | D | Win % | FP* accounts | FP* losses |",
        "|:--|:--:|--:|--:|--:|--:|--:|--:|--:|--:|",
    ]
    for name in sorted(runs, key=lambda k: -len(runs[k])):
        games = runs[name]
        ratings = [int(g["rating"]) for g in games]
        n, wins, losses, draws, rate = summary(games)
        fp = audit["collections"][name]
        rows.append(
            f"| [{name}][] | {games[0]['clock']} | {min(ratings):,}–{max(ratings):,} | "
            f"{n} | {wins} | {losses} | {draws} | {rate} | {fp['accounts']} | {fp['losses']} |"
        )
    n, wins, losses, draws, rate = summary(
        [g for games in runs.values() for g in games]
    )
    rows.append(
        f"| **Total** | | | **{n:,}** | **{wins:,}** | **{losses}** | **{draws}** | **{rate}** | "
        f"**{audit['status_counts']['closed:fair_play_violations']}** | **{audit['losses']}** |"
    )
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    runs, audit = read_data()
    data = {
        name: [
            [
                r["date"],
                r["side"][0],
                int(r["rating"]),
                r["opponent"],
                r["outcome"],
                r["chapter"].split("/study/")[1],
                r["clock"],
                r["loss_record"],
            ]
            for r in games
        ]
        for name, games in runs.items()
    }
    template = (ROOT / "scripts/speedrun_results.html").read_text(encoding="utf-8")
    payload = json.dumps(
        [data, audit], ensure_ascii=False, separators=(",", ":")
    ).replace("<", r"\u003c")
    assert template.count("__SNAPSHOT__") == template.count("__KING__") == 1
    guide = ROOT / "guides/speedrun-results.md"
    intro, rest = guide.read_text(encoding="utf-8").split("<!-- results:start -->")
    _, notes = rest.split("<!-- results:end -->")
    report = (
        intro
        + "<!-- results:start -->\n\n"
        + markdown(runs, audit)
        + "\n\n<!-- results:end -->"
        + notes
    )
    outputs = {
        guide: report,
        ASSETS / "results.svg": scoreboard(runs, audit),
        ASSETS / "summary.svg": scoreboard(runs, audit, summary_only=True),
        ASSETS / "polish.svg": polish(runs[POLISH]),
        ROOT / "guides/speedrun-results.html": template.replace(
            "__KING__", king()
        ).replace("__SNAPSHOT__", payload),
    }
    for path, content in outputs.items():
        if path.suffix == ".svg":
            ElementTree.fromstring(content)
        if args.check:
            if path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Out of date: {path.name}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"Verified {len(runs)} collections and {sum(map(len, runs.values())):,} distinct game links.")


if __name__ == "__main__":
    main()
