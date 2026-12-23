"""Build the Habits guide, SVGs, study excerpts and print edition from both runs.

Install scripts/requirements-fischer.txt for the shared print dependencies.
Run with --check to validate the committed outputs without writing files.
"""

import argparse
import csv
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from xml.sax.saxutils import escape

import chess
import chess.pgn
import chess.svg
import resvg_py
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parents[1]
NAME = "building-habits-v2-comparison"
TITLE = "Building Chess Habits — What Changed in V2?"
PLAYLISTS = ["PL8N8j2e7RpPnpqbISqi1SJ9_wrnNU3rEm", "PL8N8j2e7RpPlSPzEcaZx6YFLxVjQmvJty"]
ART = "Cburnett pieces by Colin M. L. Burnett (GPL-2.0-or-later), rendered with python-chess."
LEAD = "V2 asks you to remember fewer opening choices. The clearest change comes on move three. In the last level of V1, Aman plays the Ruy López every time he gets the chance. In V2 he keeps developing the second knight. What happens to the c-pawn explains why that choice matters."
VERDICT = "For a first pass, use V2 to practise spotting danger and finding a plan. Come back to V1 for the Ruy López, the Tarrasch French, the Nimzo-Indian and the lessons on choosing a rook file before the pawns move. Keep both sets of Caro-Kann and Sicilian games together."
METHOD = "Each fraction counts how often Aman chose that move in games that reached the exact sequence with him to move. L3+ includes Levels 3 and 4. The Sicilian row allows any second move by Black. Other move orders are excluded. The 527 V2 games include 12 without an episode. These are excluded from level counts."
LEVELS = [
    ("1", "1–8", "1–10", "Develop, castle, take free pieces and simplify."),
    ("2", "9–16", "11–24", "Look for basic tactics and take more space."),
    ("3", "17–26", "25–40", "Change the move order and learn recurring replies."),
    ("4", "27–32", "41–55", "Use pawn structure and piece quality to choose a plan."),
]


# The question, arrows and explanation are editorial. The continuation is
# always read from the original score, starting after the specified ply.
@dataclass(frozen=True)
class Example:
    game: int
    ply: int
    length: int
    arrows: str
    label: str
    note: str


@dataclass(frozen=True)
class Pair:
    title: str
    question: str
    v1: Example
    v2: Example
    lesson: str
    task: str
    sources: tuple


PAIRS = [
    Pair(
        "The Ruy López or the second knight",
        "After 1.e4 e5 2.Nf3 Nc6, both games head for d4. Which white piece or pawn will take back if Black captures there?",
        Example(
            309,
            6,
            11,
            "Ge1g1 Bc2c3 Bd2d4 Yc3c3",
            "3.Bb5 Bc5  /  The Ruy López",
            "The bishop leaves c3 free for a pawn. Aman castles, plays c3 and retreats the bishop twice. When Black takes on d4, the c-pawn replaces the d-pawn. White still has two pawns abreast on e4 and d4.",
        ),
        Example(
            472,
            6,
            5,
            "Gd2d4 Bf3d4 Yc3c3",
            "3.Nc3 Nf6  /  The Four Knights",
            "The knight occupies c3. Aman opens the centre immediately with the Scotch Four Knights. His f3-knight takes back first. After the knights come off, White has a queen on d4 and a lone central pawn on e4.",
        ),
        "V1 changes course at Level 4. V2 sticks with 3.Nc3 in all 68 games with White reaching this move order across the whole collection. The Ruy still appears in V2 when an opponent plays 3.Bb5 against Aman.",
        "Cover the moves after the diagram. If you want two pawns in the centre after the exchange, which square must you leave free for the c-pawn?",
        (
            ("V1   The White repertoire", "x82SIL6XCHI", 8952),
            ("V2   Facing the Ruy as Black", "PbN-SUCz1r4", 730),
        ),
    ),
    Pair(
        "Two answers to the French",
        "Start from 1.e4 e6 2.d4 d5. Do you want Black to decide when the tension breaks, or do you want an open file now?",
        Example(
            274,
            4,
            7,
            "Gb1d2 Bd2e4 Yc3c3",
            "3.Nd2  /  Tarrasch",
            "From d2 the knight defends e4 and leaves c3 available for a pawn. There is no knight on c3 for a bishop to pin. After Black takes on e4, the knight recaptures and the bishop eventually takes its place.",
        ),
        Example(
            292,
            4,
            13,
            "Ge4d5 Be1e8",
            "3.exd5  /  Exchange",
            "Both e-pawns leave the file in two moves. White develops the knights and bishops, castles and puts a rook on e1. The knight is free to use c3. Black can contest the same file.",
        ),
        "V1 gives you a way to keep the tension. V2 settles it on move three and goes straight back to development. The choices hold in every matching game from Level 3 onwards, even though the French can arise by other move orders.",
        "Play both sequences from the same board. Stop after White’s third move. Which line leaves the b1-knight free to use c3?",
        (
            ("V1   The Tarrasch choice", "tOsISkmNwpg", 6564),
            ("V2   Exchange French game", "QNZVGWDI5hI", 2412),
        ),
    ),
    Pair(
        "Black against the queen’s pawn",
        "White has played d4, c4 and Nc3. Look at Black’s d-pawn. How will the dark-squared bishop help in each position?",
        Example(
            315,
            5,
            11,
            "Gf8b4 Bb4c3 Yc3c3",
            "1...Nf6  /  Nimzo-Indian",
            "With the knight already on f6, Black pins its counterpart on c3. White gives up a bishop on f6. After a3, Black trades on c3 and leaves White with pawns on c3 and c4. Each side has one bishop left.",
        ),
        Example(
            428,
            5,
            11,
            "Gg8f6 Bf8e7 Bc8b7",
            "1...d5  /  Queen’s Gambit Declined",
            "Black already has a pawn on d5. The knight reinforces it from f6. The dark-squared bishop breaks the pin with ...Be7. The other bishop gets a diagonal after ...b6 and ...Bb7.",
        ),
        "At Level 4 the first reply to 1.d4 changes in every game. The count covers that first reply. White still has to allow the Nimzo-Indian by playing c4 and Nc3, or offer a Queen’s Gambit with c4.",
        "Before trading on c3, say which pawn would take back. Then check whether you are actually giving your opponent the bishop pair.",
        (
            ("V1   Why the Nimzo fits Level 4", "x82SIL6XCHI", 11431),
            ("V2   The Level 4 opening review", "PbN-SUCz1r4", 3790),
        ),
    ),
    Pair(
        "Which file will open?",
        "Both players can move the f-rook to the e-file. On one board the e-pawns are still there. What does the next pawn break change?",
        Example(
            308,
            29,
            9,
            "Gf8e8 Rd3d4 Bc5d4 Be5d4",
            "Black  /  Anticipate d4",
            "Aman plays 15...Rfe8 before White breaks. After the exchanges Black’s e-pawn has gone, so the e-file is half-open for Black. The two bishops still stand in the rook’s way. On the c-file the payoff is immediate. The knight leaves c6 and the queen takes the bishop on c2.",
        ),
        Example(
            464,
            22,
            4,
            "Gf1e1 Be1e8 Ye8e8",
            "White  /  Contest an open file",
            "This is the Exchange French again. Both e-pawns have already gone. White occupies the e-file, Black challenges it and a pair of rooks comes off. The surviving black rook takes over e8.",
        ),
        "V1 turns file selection into a lesson of its own. V2 still recommends centralising the rooks at Level 4 and also uses open files when they appear. The extra step in V1 is to picture the pawn exchanges before choosing a rook.",
        "Replay the left board one capture at a time. Track the c-pawns, the e-pawns and the knight on c6. Which piece gets through first?",
        (
            ("V1   Read the exchanges", "x82SIL6XCHI", 8852),
            ("V2   The default", "fIcFrIqU7HY", 323),
            ("V2   The open file", "nqz9YxpNWkM", 1743),
        ),
    ),
    Pair(
        "The escape square and the red dot",
        "With White castled short, ask two separate questions. Where could the king escape? Which enemy piece is already looking at it?",
        Example(
            46,
            10,
            3,
            "Gh2h3 Rh3g4 Yh2h2",
            "6.h3  /  Make room",
            "White attacks the bishop and clears h2. Later 13.gxf3 opens the g-file. The king does use h2 after 15...Qg6+, but 16.Kh2 Qg2# ends the game. A bishop on f3 protects the queen. An escape square can become a trap.",
        ),
        Example(
            66,
            28,
            1,
            "Gg1h1 Rg5g1 Yg2g2",
            "15.Kh1  /  Leave the line",
            "White played h3 back on move six. Now the black queen on g5 points straight at g1 through the pawn on g2. The king steps to h1 while the pawn is still there. It does not even need the square on h2.",
        ),
        "V2 calls the escape square a snorkel. The red dot adds a different warning. When a queen or rook lines up with the king, check what happens if the piece or pawn in between moves. The alignment alone does not prove there is a tactic.",
        "Put the white king on h2 in the first game just before mate. Find the defender of g2 before deciding whether the king can capture the queen.",
        (
            ("V2   Snorkel", "txtjq9AhNbE", 215),
            ("V2   Red dot", "WyfYv36M8Qc", 5244),
            ("V2   When h3 can wait", "yNPv5lrbHDk", 4414),
        ),
    ),
    Pair(
        "When a pawn move earns its turn",
        "In both games White has castled short. White has played h3 and the rooks are on d1 and e1. What is left to do?",
        Example(
            29,
            26,
            3,
            "Ga2a4 Bb2b3 Yd1d1 Ye1e1",
            "14.a4  /  The original fallback",
            "White makes space away from the king. After Black castles long, b3 controls a4 and c4. V1 already gives the player a safe way to spend a move when the planned development is complete.",
        ),
        Example(
            1,
            24,
            7,
            "Gb2b4 Ba2a4 Rd7d5",
            "13.b4  /  The future RPM",
            "This is the first V2 game, before the acronym arrives. White pushes b4 and a4. Black’s central break ...d5 changes the job immediately. Aman stops pushing and takes on d5, bringing his rook into play.",
        ),
        "RPM means Random Pawn Move. V2 gives the familiar fallback a short name in Episode 2. At Level 3 Aman adds a priority. Look for a useful central push before making a quiet move on the wing.",
        "Before pushing a wing pawn, check for threats, unfinished development and a useful central break. Then check which squares the pawn will stop guarding.",
        (
            ("V1   Random pawn moves", "p8pZbhjL-fQ", 6427),
            ("V2   Naming RPM", "dptb79elO04", 1123),
            ("V2   Centre first", "_tihMB7Nsko", 2321),
        ),
    ),
    Pair(
        "The same Caro-Kann trap",
        "Both games reached 1.e4 c6 2.Nf3 d5 3.Nc3 dxe4 4.Nxe4 Bf5 5.Ng3 Bg6 6.h4 h6 7.Ne5 Bh7 8.Qh5 g6 9.Bc4. What did Black’s ninth move change?",
        Example(
            268,
            18,
            1,
            "Gc4f7 Be5f7 Be5d7 Rh5h5",
            "9...gxh5  /  Mate in one",
            "Black has just taken the queen. The c4-bishop still sees f7. The knight on e5 protects f7 and covers the king’s flight square on d7. The bishop delivers mate before Black can use the extra material.",
        ),
        Example(
            513,
            18,
            6,
            "Gh5e2 Rc4e6 Ye6e6",
            "9...e6  /  Save the queen",
            "Black puts a pawn on the bishop’s diagonal. The bishop can no longer reach f7 and the queen is still attacked by g6. Aman retreats to e2. It is the knight that takes on f7 two moves later and goes on to capture the h8-rook.",
        ),
        "Both runs use the Two Knights from Level 3. The difference on these boards comes from the opponent. V1 also met 9...e6 in games 291 and 352. In V2 the earlier Exchange approach gives way to 3.Nc3 in Episode 26.",
        "Go back one move in either full game. Alternate ...gxh5 and ...e6. Identify the blocked diagonal before deciding whether to save the queen.",
        (
            ("V1   Two Knights lesson", "7u8KXf-KzEE", 802),
            ("V2   First Level 3 example", "MPWq-bRHEn4", 3384),
        ),
    ),
    Pair(
        "The delayed Alapin against the Sicilian",
        "Black plays ...d6 and ...Nc6 in opposite orders. Both games reach the same position after 5...g6. Why is the pawn on d4 worth keeping?",
        Example(
            297,
            10,
            7,
            "Gd4d5 Bd5c6 Yc6c6",
            "6.d5  /  Gain a tempo",
            "White played 3.c3 so that after 4.d4 cxd4 the c-pawn could recapture. Now it advances again and attacks the knight on c6. The exchange on e5 leaves the white pawn on d5, gaining space.",
        ),
        Example(
            271,
            18,
            2,
            "Gd5e6 Bc8e6 Ye6e6",
            "10.dxe6  /  Release the tension",
            "Fast-forward the same line through 9.Bd3. In V1 Black developed with ...Bg7. Here ...e6 attacks d5 immediately. Aman trades on e6 and Black develops the c8-bishop by recapturing.",
        ),
        "The shared recipe is 1.e4 c5 2.Nf3, then c3 and d4. Aman reaches the same central structure by two move orders. The advance to d5 gains time when a knight stands on c6.",
        "Trace the pawn that started on c2 through both games. When Black challenges it with ...e6, which black piece benefits if White takes?",
        (
            ("V1   The setup", "qK0Ds5vLAjE", 2854),
            ("V2   Build the centre", "O4sskxURwtk", 4868),
            ("V2   Hit the knight", "oeCY0rJ5aYc", 1674),
        ),
    ),
    Pair(
        "How to find a knight outpost",
        "Look at the opposing pawns first. Which square can a knight occupy without being chased away by a neighbouring pawn?",
        Example(
            337,
            24,
            3,
            "Gf4d5 Bc3d5 Yd5d5",
            "13.Nfd5  /  Bring a spare",
            "Black’s c-pawn has already passed the point where it could attack d5, and the e-pawn has gone. Both white knights can jump there. When Black takes the first one, the second takes its place.",
        ),
        Example(
            501,
            34,
            3,
            "Gc3a4 Ba4c5 Bd4c5 Yc6c6",
            "18.Na4  /  Block a weak pawn",
            "Black’s b-pawn recaptured on c6. The d-pawn has already advanced to d5. White uses a4 to reach c5, where the d4-pawn protects the knight. From c5 it stops the weak c6-pawn advancing.",
        ),
        "V1 starts with the hole on d5. V2 starts with a backward pawn and looks one square in front of it. Both questions lead to a square a knight can hold. A piece can still trade off the knight, so look for a replacement.",
        "Name the two enemy pawns that would normally attack your proposed outpost. Then find the shortest safe route for a knight to get there.",
        (
            ("V1   The hole on d5", "TISxvO2dr1c", 110),
            ("V2   The backward pawn", "THNFJ5NfbOM", 2073),
            ("V2   The plan", "THNFJ5NfbOM", 2492),
        ),
    ),
    Pair(
        "The king in a pawn ending",
        "Forget the opening for a moment. If you could move your king twice, which pawn would you defend or capture?",
        Example(
            382,
            107,
            5,
            "Ge6d6 Bd6d5 Bc6c5 Yd5d5",
            "Black  /  Escort the pawns",
            "White’s king is touching d5. From d6 the black king keeps that pawn safe and controls c5. When White retreats, Black advances the c-pawn with support and then brings up the b-pawn.",
        ),
        Example(
            427,
            132,
            11,
            "Ge3f4 Bf4f5 Be5e8 Yf5f5",
            "White  /  Remove the last pawn",
            "White’s king can take the f5-pawn in two moves. That leaves two passed pawns, on e5 and g5. After e6 the king follows to f6, covering e7 so the e-pawn can advance and promote.",
        ),
        "Both courses carry the first-level advice to activate the king into concrete endgame calculation. V1 also names the standard Lucena and Philidor rook endings in the Level 4 syllabus. V2 revisits opposition and rook placement behind passers.",
        "Play each ending without the arrows. Call out the pawn your king protects after each move. Stop the second game when the first pawn queens.",
        (
            ("V1   Endgame syllabus", "x82SIL6XCHI", 219),
            ("V2   Opposition", "2toziMrJXQ0", 5497),
            ("V2   Rook behind a passer", "22H4WFhkruM", 5632),
        ),
    ),
]

PROMPTS = [
    (
        "Which pawn can prepare d4 once White has castled?",
        "Can White play d4 at once? Find the two recaptures if Black exchanges twice.",
    ),
    (
        "Keep the centre intact and protect e4 without blocking the c-pawn.",
        "How can White open a file now for a rook to use after castling?",
    ),
    (
        "How can Black pin the knight that supports e4?",
        "Develop a knight to reinforce d5. Where will both bishops go?",
    ),
    (
        "Which file will become half-open for Black if White breaks with d4 and the central pawns are traded?",
        "Which file is open for both sides? Choose a rook and follow the exchange.",
    ),
    (
        "Attack the bishop and make a flight square in one move.",
        "The queen is lined up with the king. Can you sidestep without moving a pawn?",
    ),
    (
        "Which wing offers room for a pawn push away from your king?",
        "Gain space on the queenside. When must you turn back to the centre?",
    ),
    (
        "Black just took your queen. What does the knight on e5 cover?",
        "Black played ...e6 instead of taking your queen. Can the bishop still get to f7?",
    ),
    (
        "How can the pawn that started on c2 gain time against the knight?",
        "Black played ...e6. If you exchange pawns, which piece will recapture?",
    ),
    (
        "Find a square that both knights can occupy in succession.",
        "Find the backward pawn. How can the knight reach the square in front of it?",
    ),
    (
        "Keep d5 safe and prepare the c-pawn’s advance.",
        "How quickly can you take Black’s last pawn and promote?",
    ),
]
RUNNER = {1: "VBKN", 2: "habitual"}
ROWS = [
    ("L4", "1.e4 e5 2.Nf3 Nc6", "e4 e5 Nf3 Nc6", ("Bb5", 7), ("Nc3", 8)),
    ("L4", "1.d4", "d4", ("Nf6", 14), ("d5", 18)),
    ("L3+", "1.e4 e6 2.d4 d5", "e4 e6 d4 d5", ("Nd2", 8), ("exd5", 12)),
    ("L3+", "1.e4 c6 2.Nf3 d5", "e4 c6 Nf3 d5", ("Nc3", 7), ("Nc3", 15)),
    ("L3+", "1.e4 c5 2.Nf3 (any reply)", "e4 c5 Nf3 *", ("c3", 35), ("c3", 22)),
]
CHECKLIST = [
    "Decide who takes back on d4 before you put a knight on c3.",
    "Check the king’s escape square and the lines aimed at it separately.",
    "Finish development and look for a central break before an RPM.",
    "Picture the next pawn exchanges before choosing a rook file.",
    "Find a pawn that cannot advance, then examine the square in front.",
    "In a pawn ending, give the king a target and count the moves to promotion.",
]
EVANS = "One more line to keep from both runs is the Evans Gambit defence. After 1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5 4.b4 Bxb4 5.c3 Be7 6.d4, ...Na5 attacks the bishop on c4. See V1 games 334 and 360 and V2 game 499."


def video(key, s):
    return f"https://youtu.be/{key}?t={s}s"


def episode(h):
    return int(
        (h.get("YouTubeVideo") or h.get("YouTubeEpisode") or "0")
        .removeprefix("Part ")
        .split()[0]
    )


def read_games(v):
    scores = []
    with (ROOT / f"pgn/building-habits-v{v}-games.pgn").open(encoding="utf-8") as f:
        while g := chess.pgn.read_game(f):
            assert not g.errors and RUNNER[v] in (
                g.headers["White"],
                g.headers["Black"],
            )
            b = g.board()
            san = []
            for move in g.mainline_moves():
                san.append(b.san(move))
                b.push(move)
            scores.append((g, san))
    assert len(scores) == (394 if v == 1 else 527)
    assert sum(not episode(g.headers) for g, _ in scores) == (0 if v == 1 else 12)
    return scores


def audit(games):
    def replies(v, seq, start=0):
        prefix = seq.split()
        n = len(prefix)
        side = "White" if n % 2 == 0 else "Black"
        return [
            moves[n]
            for g, moves in games[v]
            if g.headers[side] == RUNNER[v]
            and episode(g.headers) >= start
            and len(moves) > n
            and all(x == "*" or x == y for x, y in zip(prefix, moves))
        ]

    assert replies(2, ROWS[0][2]) == ["Nc3"] * 68
    for v, n in [(1, 334), (1, 360), (2, 499)]:
        assert games[v][n - 1][1][:12] == [
            "e4",
            "e5",
            "Nf3",
            "Nc6",
            "Bc4",
            "Bc5",
            "b4",
            "Bxb4",
            "c3",
            "Be7",
            "d4",
            "Na5",
        ]
    for n in (291, 352):
        assert games[1][n - 1][1][:18] == games[2][512][1][:18]
    rows = []
    for level, label, prefix, *choices in ROWS:
        row = [level, label]
        for v, (move, count) in enumerate(choices, 1):
            start = ([27, 41] if level == "L4" else [17, 25])[v - 1]
            played = replies(v, prefix, start)
            assert played == [move] * count, (v, label, played)
            row.append(
                f"{'1...' if prefix == 'd4' else '3.'}{move}   {played.count(move)}/{len(played)}"
            )
        rows.append(row)
    return rows


@dataclass
class Panel:
    example: Example
    side: str
    caption: str
    line: str
    study: str
    clip: str
    path: str
    svg: str
    chapter: chess.pgn.Game


def panel(i, v, pair, games, index):
    ex = pair.v1 if v == 1 else pair.v2
    g = games[v][ex.game - 1][0]
    h = g.headers
    moves = list(g.mainline_moves())
    b = g.board()
    for m in moves[: ex.ply]:
        b.push(m)
    side = "White" if b.turn else "Black"
    assert h[side] == RUNNER[v]
    row = index[(f"Building Habits V{v}", str(ex.game))]
    assert row["side"] == side and row["opponent"] == h["Black" if b.turn else "White"]
    study = row["chapter"] + f"#{ex.ply}"
    q = parse_qs(urlparse(h["YouTubeURL"]).query)
    clip = video(q["v"][0], int(q["t"][0].rstrip("s")))
    caption = f"V{v}   /   Game {ex.game}   /   {side} to move"
    line = moves[ex.ply : ex.ply + ex.length]
    assert len(line) == ex.length and ex.arrows.split()[0][1:] == line[0].uci(), (
        ex,
        line,
    )
    arrows = [chess.svg.Arrow.from_pgn(a) for a in ex.arrows.split()]
    svg = str(chess.svg.board(b, orientation=b.turn, arrows=arrows, size=480))
    title = escape(f"{pair.title} — {caption} — {ex.label}")
    svg = svg.replace(">", f"><title>{title}</title><metadata>{ART}</metadata>", 1)
    path = f"assets/{NAME}/{i:02}-v{v}.svg"
    out = chess.pgn.Game()
    out.setup(b)
    for key in ("Date", "White", "Black", "YouTubeTimestamp"):
        out.headers[key] = h[key]
    name = f"{i:02} V{v} | {pair.title}"
    out.headers.update(
        Event=name,
        ChapterName=name,
        Round=str(2 * i - 2 + v),
        Orientation=side.lower(),
        Site=study,
        YouTubeURL=clip,
        SourceGame=str(ex.game),
    )
    out.comment = f"V{v}, game {ex.game}. {side} to move. {PROMPTS[i - 1][v - 1]}"
    node = out
    for m in line:
        node = node.add_variation(m)
    if node.board().is_checkmate():
        out.headers["Result"] = node.board().result()
    node.comment = f"{ex.note} Full game {study} | Video {clip}"
    return Panel(ex, side, caption, b.variation_san(line), study, clip, path, svg, out)


def mdtable(head, rows):
    return "\n".join(
        "| " + " | ".join(row) + " |" for row in (head, ["---"] * len(head), *rows)
    )


def markdown(panels, rows):
    parts = [
        f"# {TITLE}",
        LEAD,
        VERDICT,
        f"[Side-by-side PDF]({NAME}.pdf) · [20 replayable positions](../pgn/{NAME}.pgn) · [V1 guide](building-habits-v1.md) · [V2 guide](building-habits-v2.md)",
        "## Guide map",
    ]
    toc = [
        f"[{i}. {p.title}](#{i}-"
        + p.title.lower().replace("’", "").rstrip("?").replace(" ", "-")
        + ")"
        for i, p in enumerate(PAIRS, 1)
    ]
    parts += [
        "- **What changed** — "
        + " · ".join(toc[:4])
        + "\n- **New teaching cues** — "
        + " · ".join(toc[4:6])
        + "\n- **What carries over** — "
        + " · ".join(toc[6:])
        + " · [Checklist](#practical-checklist)",
        "## How much simpler is V2?",
        "The opening repertoire is smaller. The positional work still asks you to calculate. Take the knight routes in [pair 9](#9-how-to-find-a-knight-outpost). V1 points to a hole on d5 and asks how to keep a knight there. V2 starts with a weak pawn on c6 and asks you to find the square, the piece and the route. The answer starts with a move to the edge of the board.",
        "There’s also a difference between a new name and a new decision. V1 already uses a spare pawn push after development. V2 calls it **RPM**. The **red dot** gives you a separate reason to interrupt development and move the king, even when you have already made an escape square.",
        "## The four levels",
        "V1 runs for about 63½ hours across 32 parts and 394 games. V2 covers about 91.6 hours across 55 episodes and 527 games. Follow the level boundaries when comparing the runs. By episode 30 V1 is already at Level 4 while V2 is still at Level 3.",
        mdtable(["Level", "V1 parts", "V2 episodes", "Shared focus"], LEVELS),
        "## What Aman played",
        mdtable(["Level", "Position before Aman’s move", "V1", "V2"], rows),
        METHOD,
        "View each board from Aman’s side. Green shows the move played, blue shows support or a route, red marks danger or a pawn break and gold picks out a square. Click a board to replay the full game on Lichess. For a test without arrows, open the PGN and choose a chapter. The notes follow the moves.",
    ]
    for i, (pair, both) in enumerate(zip(PAIRS, panels), 1):
        parts.extend(
            [
                f"## {i}. {pair.title}",
                pair.question,
                mdtable(
                    [p.caption for p in both],
                    [
                        [
                            f'<a href="{p.study}"><img src="{p.path}" width="365" alt="{escape(p.caption)}. {escape(p.example.label)}"/></a>'
                            for p in both
                        ],
                        [f"**{p.example.label}**" for p in both],
                        [f"`{p.line}`" for p in both],
                        [p.example.note for p in both],
                        [
                            f"[Replay game {p.example.game}]({p.study}) · [Video]({p.clip})"
                            for p in both
                        ],
                    ],
                ),
                pair.lesson,
                "**Try it.** " + pair.task,
                " · ".join(
                    f"[{s.replace('   ', ' — ')}]({video(key, t)})"
                    for s, key, t in pair.sources
                ),
            ]
        )
        if i == 1:
            parts.append("[All seven White games in the Ruy López guide](ruy-lopez.md)")
        if i == 4:
            parts.append(
                "[Try the rook decision on Lichess](https://lichess.org/study/6wHZjuWz/9qvk3MCl) · [Eight rook lessons with games and timestamps](../sources/building-habits-v1.md#rook-placement)"
            )
        if i == 8:
            parts.append(
                EVANS + " [Aman’s Evans review](https://youtu.be/fIcFrIqU7HY?t=187s)"
            )
    parts += [
        "## Practical checklist",
        "\n".join(f"{i}. {t}" for i, t in enumerate(CHECKLIST, 1)),
        "## Sources and scope",
        "The moves and counts come from the two complete game collections. The teaching comparisons use the timestamped lesson indexes. Each board shows an actual game position. The questions and explanations are editorial, and the continuations show what Aman played. Video links below boards start at the game. The separate lesson links can lead to another game or review.",
        "\n".join(
            f"- [V{v} playlist](https://www.youtube.com/playlist?list={key}) · [Game scores](../pgn/building-habits-v{v}-games.pgn) · [Source index and lesson timestamps](../sources/building-habits-v{v}.md)"
            for v, key in enumerate(PLAYLISTS, 1)
        ),
        "Teaching by GM Aman Hambleton, chessbrah EXTRA. Thanks to SicilianSalad for the original V1 game collection. Original videos belong to their respective rights holders. "
        + ART,
    ]
    return "\n\n".join(parts) + "\n"


INK = "#182F30"
GREEN = "#135749"
OCHRE = "#935014"
MUTED = "#465E5B"
LINK = "#166277"
W, H = A4
LEFT = 34
WIDTH = W - 2 * LEFT
COL = (WIDTH - 22) / 2
REG, BOLD, SERIF = "Helvetica", "Helvetica-Bold", "Times-Bold"


def pdf(panels, rows):
    data = BytesIO()
    c = Canvas(data, pagesize=A4, invariant=True)
    c.setTitle(TITLE)
    c.setAuthor("Chessbrah Speedrun Opening Guides")

    def box(x, y, w, h, color):
        c.setFillColor(color)
        c.rect(x, y, w, h, fill=1, stroke=0)

    def line(x, y, s, size=10, font=REG, color=INK):
        assert x + c.stringWidth(s, font, size) < W - LEFT + 1, (s, x)
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(x, y, s)

    def para(x, y, s, w=WIDTH, size=10.8, step=14.2, font=REG, color=INK):
        for t in simpleSplit(s, font, size, w):
            line(x, y, t, size, font, color)
            y -= step
        return y

    def link(x, y, s, url, size=9.1):
        n = c.stringWidth(s, BOLD, size)
        line(x, y, s, size, BOLD, LINK)
        box(x, y - 2.4, n, 0.45, LINK)
        rect = (x, y - 4, x + n, y + size)
        if isinstance(url, int):
            c.linkRect("", str(url), rect, relative=0, thickness=0)
        else:
            c.linkURL(url, rect, thickness=0)
        return x + n + 20

    def frame(i, title):
        c.bookmarkPage(str(i))
        c.addOutlineEntry(title, str(i))
        box(LEFT, H - 29, WIDTH, 3, GREEN)
        box(LEFT, H - 29, 63, 3, "#E2A055")
        line(
            LEFT,
            795,
            "BUILDING CHESS HABITS     /     AMAN HAMBLETON                                      V1    +    V2",
            9,
            BOLD,
            GREEN,
        )
        if i:
            link(489, 795, "Guide map", 0)
        box(LEFT, 40, WIDTH, 0.6, "#AAC0B9")
        line(
            LEFT,
            25,
            "chessbrah EXTRA    /    Teaching by GM Aman Hambleton",
            8.4,
            BOLD,
            GREEN,
        )
        line(335, 25, "Cburnett pieces   ·   GPL-2.0-or-later", 8, REG, MUTED)
        line(530, 25, f"{i + 1:02} / 11", 8, BOLD, GREEN)

    def table(y, heads, values, offsets):
        for j, row in enumerate([heads] + list(values)):
            box(
                LEFT,
                y - 5,
                WIDTH,
                20,
                GREEN if not j else ("#E8F1ED" if j % 2 else "#F5F7F4"),
            )
            for k, (s, x) in enumerate(zip(row, offsets)):
                assert (
                    c.stringWidth(s, BOLD, 9.7) < (offsets + [WIDTH])[k + 1] - x - 6
                ), s
                line(
                    LEFT + x + 9,
                    y + 1,
                    s,
                    9.7,
                    BOLD if not j or not k else REG,
                    "#FFFFFF" if not j else INK,
                )
            y -= 20

    frame(0, "Guide map and opening counts")
    line(LEFT, 751, "What changed in V2?", 34, SERIF)
    line(
        LEFT,
        727,
        "V1    394 games   /   32 parts   /   63.5 hours                 V2    527 games   /   55 episodes   /   91.6 hours",
        10.7,
        BOLD,
        OCHRE,
    )
    para(LEFT, 700, LEAD, size=11.6, step=15.2)
    line(LEFT, 632, "The four levels", 18, SERIF)
    table(
        607,
        ["Level", "V1 parts", "V2 episodes", "Shared focus"],
        LEVELS,
        [0, 54, 126, 210],
    )
    line(LEFT, 490, "What Aman played", 18, SERIF)
    table(
        465,
        ["Level", "Position before Aman’s move", "V1", "V2"],
        rows,
        [0, 54, 264, 396],
    )
    para(LEFT, 342, METHOD, size=9.6, step=12.5, color=MUTED)
    line(LEFT, 276, "Ten pairs to play through", 18, SERIF)
    for n, p in enumerate(PAIRS):
        link(
            LEFT + (COL + 22) * (n // 5),
            250 - 20 * (n % 5),
            f"{n + 1:02}    {p.title}",
            n + 1,
            10.4,
        )
    para(LEFT, 139, VERDICT, size=10.4, step=13.5)
    para(
        LEFT,
        86,
        "Green shows the move played, blue a route or support, red a threat or pawn break, and gold a key square. Select a board to replay the game. The lesson links can point to a separate review.",
        size=9.5,
        step=12,
        color=MUTED,
    )
    link(
        LEFT, 52, "V1 playlist", "https://www.youtube.com/playlist?list=" + PLAYLISTS[0]
    )
    link(
        128, 52, "V2 playlist", "https://www.youtube.com/playlist?list=" + PLAYLISTS[1]
    )
    line(
        229,
        52,
        "V1 collection by SicilianSalad    /    Videos belong to their rights holders.",
        8.5,
        REG,
        MUTED,
    )
    c.showPage()
    for i, (pair, both) in enumerate(zip(PAIRS, panels), 1):
        frame(i, pair.title)
        line(LEFT, 755, f"{i:02}", 23, BOLD, OCHRE)
        line(LEFT + 41, 754, pair.title, 26, SERIF)
        assert para(LEFT, 729, pair.question, size=11.6, step=14.8) >= 682
        for v, p in enumerate(both):
            x = LEFT + v * (COL + 22)
            color = GREEN if not v else OCHRE
            box(x, 663, COL, 20, color)
            line(x + 10, 669, p.caption, 10, BOLD, "#FFFFFF")
            image = ImageReader(
                BytesIO(
                    resvg_py.svg_to_bytes(svg_string=p.svg, width=1050, height=1050)
                )
            )
            c.drawImage(image, x, 405, COL, COL, mask="auto")
            c.linkURL(p.study, (x, 405, x + COL, 405 + COL), thickness=0)
            line(x, 384, p.example.label, 12.4, BOLD, color)
            y = para(x, 365, p.line, COL, 10.2, 13.1, BOLD)
            y = para(x, y - 5, p.example.note, COL, 10.55, 13.25)
            assert y >= 222, (i, v, y)
            link(x, 216, f"Replay game {p.example.game}", p.study)
            link(x + 112, 216, "Watch game", p.clip)
        box(LEFT, 198, WIDTH, 0.7, "#AAC0B9")
        line(LEFT, 176, "Compare the decisions", 16, SERIF, GREEN)
        y = para(LEFT, 157, pair.lesson, size=10.6, step=13.3)
        assert y >= 102, (i, y)
        box(LEFT, 73, WIDTH, 37, "#F9EFDD")
        line(LEFT + 9, 88, "TRY IT", 9.6, BOLD, OCHRE)
        assert para(LEFT + 58, 95, pair.task, WIDTH - 70, 10.3, 12.7) >= 69
        x = LEFT
        for label, key, s in pair.sources:
            x = link(x, 52, label, video(key, s))
        c.showPage()
    c.save()
    return data.getvalue()


def build(check):
    games = {v: read_games(v) for v in RUNNER}
    rows = audit(games)
    with (ROOT / "sources/speedrun-results.csv").open(encoding="utf-8") as f:
        index = {(row["collection"], row["game"]): row for row in csv.DictReader(f)}
    panels = [
        [panel(i, v, pair, games, index) for v in RUNNER]
        for i, pair in enumerate(PAIRS, 1)
    ]
    flat = [p for both in panels for p in both]
    files = {"guides/" + p.path: p.svg.encode() for p in flat}
    files[f"guides/{NAME}.md"] = markdown(panels, rows).encode()
    files[f"pgn/{NAME}.pgn"] = (
        "\n\n".join(str(p.chapter) for p in flat) + "\n"
    ).encode()
    files[f"guides/{NAME}.pdf"] = pdf(panels, rows)
    for name, data in files.items():
        path = ROOT / name
        if check:
            if path.read_bytes() != data:
                raise SystemExit(f"Out of date: {name}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    print(
        f"Verified {sum(map(len, games.values()))} games, {len(rows)} opening comparisons and {len(flat)} positions."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)
