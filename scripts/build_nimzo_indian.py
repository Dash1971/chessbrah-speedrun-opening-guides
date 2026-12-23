"""Build the six-game Nimzo guide. Use --check for validation, --pdf for print."""

import argparse
import csv
import json
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

import chess
import chess.pgn
import chess.svg
from build_ruy_lopez import read_pgn, stamp, verify_notation, video

ROOT = Path(__file__).resolve().parents[1]
NAME = "nimzo-indian"
TOPICS = {
    315: "A knight on c5 and a passed h-pawn",
    325: "When the d-file opens",
    331: "The bishop lives to take on f2",
    357: "Close the centre and use the b-file",
    368: "The order of captures on d4 and e4",
    393: "From b7 to the h-file",
}
TESTS = [
    (
        357,
        9,
        "Hold the centre",
        [
            "White has just pushed d5. How can Black keep the centre closed and threaten a pawn fork?",
            "The pawn on e5 threatens to advance and attack two pieces at once. Find the two pieces before going on.",
            "The queen now backs up the bishop on d3. Can you block the c-pawn, attack that bishop and clear a diagonal in one move?",
            "The knight on c5 does all three. White has no b-pawn to chase it with, and the d-pawn has gone too far.",
        ],
    ),
    (
        368,
        12,
        "Which pawn first?",
        [
            "The bishop on g3 attacks e5. Win a pawn without leaving your own e-pawn available for recapture.",
            "The e-pawn escapes by capturing. What can White do about the doubled c-pawns?",
            "White has repaired the pawns. Which central pawn can you take with an attack on the bishop?",
            "The knight takes e4 and attacks g3. The bishop on b7 protects the knight.",
        ],
    ),
    (
        357,
        21,
        "Delay the recapture",
        [
            "White just took the c5-knight. Find a forcing move that wins more than the bishop.",
            "The pawn forks king and rook. The king must move first.",
            "The king has chosen f1. Which capture comes with another check?",
            "The rook is gone and the pawn attacks f1. White still has no time to save the bishop.",
            "The king took your pawn. Which piece has been waiting on c5 since move 21?",
            "Now take the bishop. The two checks bought enough time to win a rook before completing the original exchange.",
        ],
    ),
]


def load(suffix):
    return json.loads(
        (ROOT / f"sources/{NAME}-{suffix}.json").read_text(encoding="utf8")
    )


def write(rel, data, check):
    path = ROOT / rel
    if isinstance(data, str):
        data = (data.rstrip() + "\n").encode()
    if check:
        if path.read_bytes() != data:
            raise ValueError(f"Stale file: {path}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def export(games, key, check):
    data = "\n\n".join(g.accept(chess.pgn.StringExporter(columns=None)) for g in games)
    for g, copy in zip(games, read_pgn(data), strict=True):
        assert g.headers == copy.headers and str(copy) == str(g)
    write(f"pgn/{NAME}-{key}.pgn", data, check)


def san(moves):
    return moves.replace(". ", ".")


def link(n, ply):
    return f"{urls[n]}#{ply}"


def clip(x):
    return video(games[x["game"]], x["discussion"])


def filename(i, x):
    return f"assets/{NAME}/diagram-{i:02}-{x['id']}.svg"


def draw(i, x, b, check):
    colors = {"G": "#15781bcc", "B": "#003088cc", "R": "#cc3333cc", "Y": "#e6a700cc"}
    arrows = []
    for code in x["arrows"]:
        a = chess.svg.Arrow.from_pgn(code)
        a.color = colors[code[0]]
        arrows.append(a)
    svg = str(
        chess.svg.board(
            b,
            orientation=chess.BLACK,
            arrows=arrows,
            size=480,
            coordinates=True,
            lastmove=b.peek(),
        )
    )
    meta = f"<title>{escape(x['question'])}</title><desc>Game {x['game']} / {b.fen()} / {escape(x['caption'])}</desc><metadata>Cburnett pieces by Colin M. L. Burnett, GPL-2.0-or-later. Rendered with python-chess. See THIRD_PARTY_NOTICES.md.</metadata>"
    svg = svg.replace(">", ">" + meta, 1)
    write("guides/" + filename(i, x), svg, check)
    return svg


def chapter(i, x, b, short, test=None):
    n = x["game"]
    g = games[n]
    h = g.headers
    p = x["ply"]
    moves = list(g.mainline_moves())
    title = f"{i:02}  " + ("Test | " + test[2] if test else x["question"])
    result = chess.pgn.Game()
    result.headers.update(
        Event=title,
        ChapterName=title,
        Site=link(n, p),
        Round=str(i),
        Date=h["Date"],
        White=h["White"],
        Black=h["Black"],
        ArchiveID=f"G{n}",
        Orientation="black",
        YouTubeURL=clip(x),
        YouTubeVideo=h["YouTubeVideo"],
        YouTubeTimestamp=stamp(x["discussion"]),
        Video=clip(x),
    )
    if short:
        result.setup(b)
        result.headers.update(
            StudyName="Play the Nimzo-Indian | Building Habits with Aman",
            SetupMoves=g.board().variation_san(moves[:p]),
        )
        node = result
    else:
        result.comment = f"Game {n} / Aman as Black. {h['YouTubeVideo']} near {stamp(x['discussion'])} {clip(x)}"
        node = result.add_line(moves[:p])
    assert node.board().fen() == x["fen"]
    if test:
        node.comment = test[3][0]
        for j, note in enumerate(test[3][1:]):
            node = node.add_variation(moves[p + j])
            node.comment = note
    else:
        node.comment = x["question"]
        if not short:
            node.set_arrows([chess.svg.Arrow.from_pgn(a) for a in x["arrows"]])
        for j, move in enumerate(moves[p : p + len(x["continuation"])]):
            node = node.add_variation(move)
            if j == 0:
                node.comment = x["caption"]
            elif j < len(x["continuation"]) - 1:
                node.comment = x["follow_up"][j - 1]
        node.comment = (node.comment + " " + x["lesson"]).strip()
        for alt in x.get("variations", []):
            branch = result
            for m in moves[p if short else 0 : alt["ply"]]:
                branch = branch.variation(m)
            for token in alt["moves"]:
                board = branch.board()
                move = board.parse_san(token)
                assert board.san(move) == token
                branch = branch.add_variation(move)
            assert not branch.is_mainline()
            branch.comment = "Analysis. " + alt["comment"]
    if short:
        node.comment += f" Game {n} / {clip(x)}"
        assert not result.arrows() and all(n.comment for n in result.mainline())
    return result


def build_games(check):
    archive = read_pgn(
        (ROOT / "pgn/building-habits-v1-games.pgn").read_text(encoding="utf8")
    )
    assert len(archive) == 394
    prefix = ["d2d4", "g8f6", "c2c4", "e7e6", "b1c3", "f8b4"]
    for n, g in enumerate(archive, 1):
        if (
            g.headers["Black"] == "VBKN"
            and [m.uci() for m in list(g.mainline_moves())[:6]] == prefix
        ):
            games[n] = g
    assert list(games) == list(TOPICS)
    assert sorted(list(g.mainline())[6].san() for g in games.values()) == [
        "Bg5",
        "Bg5",
        "Qc2",
        "Qc2",
        "e3",
        "e3",
    ]
    assert (
        sum(
            g.headers["Black"] == "VBKN"
            and int(g.headers["YouTubeVideo"].split()[1]) >= 27
            and [m.uci() for m in list(g.mainline_moves())[:2]] == prefix[:2]
            for g in archive
        )
        == 14
    )
    assert [g.headers["Result"] for g in games.values()] == ["0-1", "1-0"] + ["0-1"] * 4
    with (ROOT / "sources/speedrun-results.csv").open(encoding="utf8") as f:
        for row in csv.DictReader(f):
            if (
                row["collection"] == "Building Habits V1"
                and (n := int(row["game"])) in games
            ):
                assert (
                    row["opponent"] == games[n].headers["White"]
                    and row["side"] == "Black"
                )
                urls[n] = row["chapter"]
    original = {}
    for n, g in games.items():
        h = g.headers
        original[n] = [(node.move, node.clock()) for node in g.mainline()]
        h.pop("StudyName", None)
        h.pop("Annotator", None)
        h.update(
            ChapterName=f"G{n} | {TOPICS[n]}", ArchiveID=f"G{n}", Orientation="black"
        )
        g.comment = f"Game {n}. {TOPICS[n]}. Aman played Black. {h['YouTubeVideo']} at {h['YouTubeTimestamp']} {h['YouTubeURL']}"
        line = [node.san() for node in g.mainline()]
        assert "e5" in line[1:24:2]
        assert any(m.startswith("Bxc3") for m in line[1:20:2]) == (n != 331)
    assert (
        list(games[357].mainline_moves())[:16] == list(games[368].mainline_moves())[:16]
    )
    assert len(items) == len({x["id"] for x in items}) == 30
    full, practice, svgs = [], [], []
    for i, (x, e) in enumerate(zip(items, engine, strict=True), 1):
        g = games[x["game"]]
        p = x["ply"]
        nodes = list(g.mainline())
        b = nodes[p - 1].board()
        played = nodes[p]
        assert (
            b.is_valid() and b.turn == chess.BLACK and b.fen() == x["fen"] == e["fen"]
        )
        assert [a.san() for a in nodes[p : p + len(x["continuation"])]] == x[
            "continuation"
        ]
        assert (
            x["id"] == e["id"]
            and played.san() == e["played"]["san"]
            and x["arrows"][0] == "G" + played.move.uci()
        )
        for key in ("free", "played"):
            pv = read_pgn(f'[FEN "{b.fen()}"]\n\n' + e[key]["pv"])[0]
            assert pv.next().san() == e[key]["san"]
            assert b.variation_san(pv.mainline_moves()) == e[key]["pv"]
        svgs.append(draw(i, x, b, check))
        full.append(chapter(i, x, b, False))
        practice.append(chapter(i, x, b, True))
        played.comment += " " + x["caption"] + " " + clip(x)
        nodes[p + len(x["continuation"]) - 1].comment += " " + x["lesson"]
    for i, test in enumerate(TESTS, 31):
        n, num, *_ = test
        x = next(x for x in items if x["game"] == n and x["ply"] == 2 * num - 1)
        practice.append(chapter(i, x, chess.Board(x["fen"]), True, test))
    for n, g in games.items():
        assert original[n] == [(node.move, node.clock()) for node in g.mainline()]
    export(games.values(), "games", check)
    export(full, "repertoire", check)
    export(practice, "lichess", check)
    return svgs, full


SECTIONS = {
    1: (
        "The pin and the exchange",
        "Start with `1.d4 Nf6 2.c4 e6 3.Nc3`. White is one pawn move away from putting three pawns abreast on c4, d4 and e4. In the [King’s Indian](kings-indian-defense.md) Aman often allows that centre and attacks it later. Here he reaches for the bishop on f8 immediately.",
    ),
    5: (
        "Two games at the same crossroads",
        "Set up `4.e3 O-O 5.Bd3 d6 6.Nf3 Nbd7 7.O-O Bxc3 8.bxc3 b6`. Games 357 and 368 are identical so far. In both games Aman plays ...e5 next. To work out why, cover the black pieces for a moment and look at White’s d-pawn.",
    ),
    11: (
        "What the knight on c5 makes possible",
        "Return to game 357. After `10...Nc5 11.e4 h6 12.Re1 Bg4 13.Nh4` the knight has left f3. Look along the queen’s diagonal from d8. Which black piece is in the way?",
    ),
    15: (
        "When White pins you first",
        "The two games with `4.Bg5` had opposite results. Start with game 315. Count the bishops again after each exchange. That count determines how much White can hope to gain by opening the centre.",
    ),
    21: (
        "The loss against roelfd2",
        "Compare `4.Bg5 h6 5.Bh4 O-O 6.Nf3 d6 7.e3 Nbd7 8.Bd3 b6 9.O-O Bb7 10.Qc2` with the last game. White has kept both bishops. The queen has arrived on c2 just in time to offer a second recapture.",
    ),
    24: (
        "The bishop that stayed on the board",
        "Both remaining opponents chose `4.Qc2`. Against Boris_Rossija, Aman played ...d5 and the b4-bishop eventually took a rook. Against Salza, he castled first and traded the bishop on move ten. What changed?",
    ),
    27: (
        "A second answer to Qc2",
        "In game 393 White developed the kingside instead of playing an early c5. Black could take time for the familiar setup. Follow the light-squared bishop all the way from c8 to b7 and back.",
    ),
}
BRIDGES = {
    1: "**The usual setup against e3.** In both examples Aman played `4.e3 O-O 5.Bd3 d6 6.Nf3`. The order matters. Moving the d-pawn prepares a square for the knight.",
    3: "[Listen to Aman’s rule of thumb in Part 30](https://youtu.be/LBj4zu_aXZg?t=3378s). Castling releases the pin. If the knight leaves c3, the bishop can end up stranded on b4. First check what White can take back with. In [game 325](#recapture) there is a second option.",
    6: "**Now rewind to move nine.** Put White’s pawn back on d4 and move the e-pawn to e4 instead. The apparently identical doubled pawns have very different prospects.",
    9: "**Try the reverse order.** In the analysis line `12...Nxe4 13.dxe5`, White gets the e-pawn back. In the game Black removed that target first. After `14.Qc2 Nxg3 15.hxg3 Nf6` White had also lost the bishop pair. [Aman explains why he started on d4](https://youtu.be/QJy3p0TOfQw?t=1106s).",
    10: "Remember this retreat. In [game 393](#recycle) the same bishop will make the same move for a different reason.",
    11: "**Test the other knight.** After `13...Ncxe4` the queen still cannot see h4. If you announce only ‘knight takes e4’, you have left out the most important part of the move.",
    12: "After `18.Kxg2 f5 19.Qe2 Qxe2 20.Rxe2 f4 21.Bxc5` White finally removes the knight. Pause before taking the bishop back.",
    13: "The pawn that started on b7 has just arrived on c5. White’s b-pawn left the file much earlier. Aman spotted the empty file with `24...Rab8 25.Rd2 Rb6 26.Kf1 Rfb8`.",
    14: "The passed a-pawn cost White a rook. Black then collected both doubled pawns with `38...Rxc3 39.Kf5 Rxc4`. [Watch the finish](https://youtu.be/LBj4zu_aXZg?t=3836s) to see why giving back one rook made promotion easier.",
    16: "Aman played `9.Nf3 e5 10.Bd3 Nc6 11.Bc2 Bg4`. He wanted White to chase his knight. [He explains the invitation before White plays d5](https://youtu.be/x82SIL6XCHI?t=11544s).",
    18: "**Choose the rook file before it opens.** Which white pawn can still challenge Black’s kingside? Aman anticipated h4. He played `16...Kh7 17.O-O-O g5 18.Rg3 Rg8 19.Rdg1 Rg6 20.Qe2 Rag8`. Lifting the first rook to g6 let the second rook join it. [Aman’s review](https://youtu.be/x82SIL6XCHI?t=11844s) is a useful companion to the [V1 rook lessons](../sources/building-habits-v1.md#rook-placement).",
    20: "White tried `27.e5 dxe5` and resigned. A useful way to remember this game is to replay it from White’s side. Find a way to activate the c2-bishop while a knight controls d3 and the king is still on c1.",
    22: "After `14.dxe5 Nxe5 15.Nxe5 dxe5` White used the d-file. By `24.Rd7 Qe6 25.Rxc7 Rh8 26.Qd7 Qf6 27.Qe7` the white queen and rook had both reached the seventh rank. Black was short of time. Find the danger before looking at the next board.",
    23: "**Analysis.** Stockfish prefers `27...Qxe7 28.Rxe7`, leaving White better. After the game move, `27...Qf5 28.Bxe5+ Kg6 29.Bxh8` wins the rook. In the actual game White played `28.Qxe5+ Kh7 29.Qxf5+ Bxf5` and eventually won. Black had real counterplay earlier. The doubled pawns alone tell you very little about who stands better.",
    25: "The b4-bishop stayed put even when the queen left c2. White attacked it with a3, but Black found `14.a3 Ne4 15.Qe1 Bxc5+`. The bishop has a new diagonal. Follow it from c5 towards the white king.",
    28: "The knight has done its job. The bishop on b7 now needs a new one. Compare its view here with the open diagonal in [game 368](#long-diagonal).",
    29: "[Aman explains the king move to g7](https://youtu.be/H53lXaYoavc?t=7420s). Once the h-pawn leaves the file, a rook can go to h8. The route in the game was `23...Rh8` followed by `27...Rh7`, making room for its partner.",
}
SHEET = [
    (
        1,
        "1.d4 Nf6 2.c4 e6 3.Nc3",
        "3...Bb4",
        "Pin the knight that helps White play e4.",
    ),
    (
        2,
        "4.e3 and 5.Bd3",
        "Castle, then ...d6 and ...Nbd7",
        "Support ...e5 and leave a route to c5.",
    ),
    (
        3,
        "White castles short",
        "Consider ...Bxc3",
        "The pin has gone. Can a queen recapture?",
    ),
    (
        5,
        "9.d5 in game 357",
        "Close with ...e5",
        "Threaten ...e4, then look for ...Nc5.",
    ),
    (
        9,
        "9.e4 in game 368",
        "9...e5, then watch d4",
        "When Bg3 attacks e5, take on d4 first.",
    ),
    (15, "4.Bg5", "Ask with ...h6", "After Bxf6 Qxf6, count the bishops."),
    (
        24,
        "4.Qc2 and an early c5",
        "...d5, castle and strike with ...e5",
        "Aman kept his bishop and opened the e-file.",
    ),
    (
        27,
        "4.Qc2 and development",
        "Castle and keep the tension",
        "A queen on c2 can take back on c3.",
    ),
    (
        23,
        "Rook and queen on rank 7",
        "Watch the e5–h8 diagonal",
        "In game 325, ...Qf5 allowed Bxe5+.",
    ),
]


STUDY = "https://lichess.org/study/Ht5TZQ4C"
# Chapter order matches the published practice PGN, including its three tests.
CHAPTERS = [
    "Jswx7mhq",
    "QLA24nG3",
    "zPm2OEVl",
    "kxPwjftx",
    "l0JUk8Ho",
    "mmCNaQUR",
    "KU1BTxzZ",
    "TCtndMee",
    "o6QgIqTf",
    "8GZOA9dv",
    "TPXnytiF",
    "xAt6WDDO",
    "9oR7RP29",
    "GA0p8uSx",
    "lpbfr5aI",
    "14hskgq3",
    "miHkoC4Z",
    "vsILDnYy",
    "xd9Q3cs2",
    "sIcKBK0I",
    "WpZQBJqx",
    "PNiKhB6b",
    "wAN4Mu7P",
    "oOcVMQV7",
    "O7IT7WA8",
    "hGIBsODS",
    "7hjwVYdi",
    "T1fOHVRs",
    "E0UFAGzp",
    "FrdYujGS",
    "v4Nlb3A1",
    "1IKgNYAg",
    "o9SrHBlF",
]


def lesson(number):
    return f"{STUDY}/{CHAPTERS[number - 1]}"


def guide():
    assert len(set(CHAPTERS)) == len(CHAPTERS) == len(items) + len(TESTS)
    parts = [
        "# The Nimzo-Indian, as Aman Hambleton Plays It",
        "**A Black repertoire from Level 4 of the original Building Chess Habits series**",
        "Aman went out of his way to double White’s c-pawns. Five moves later he let White straighten them out. Why spend a bishop creating a weakness and then help your opponent fix it? [Try the position from game 368](#order).",
        f"[Play all 33 lessons on Lichess]({STUDY}) · [One-page cheat sheet](nimzo-indian-cheat-sheet.pdf) · [30 annotated examples](../pgn/nimzo-indian-repertoire.pgn) · [Six complete games](../pgn/nimzo-indian-games.pgn) · [Editable study PGN](../pgn/nimzo-indian-lichess.pgn) · [Games and videos](../sources/nimzo-indian.md) · [Stockfish checks](../sources/nimzo-indian-validation.md)",
        "In [Part 27](https://youtu.be/x82SIL6XCHI?t=11454s) Aman introduces the Nimzo as a way to study pawn weaknesses. In [Part 30](https://youtu.be/LBj4zu_aXZg?t=3405s) he explains why he chose it for Level 4. Giving up a bishop for a knight leaves you with a practical question every time the pawns meet. **Whose pieces would improve if I opened the position?**",
        "All 30 boards show **Black to move**, with Black at the bottom. Green shows Aman’s move, blue shows support or a route, red marks a threat or a problem and gold picks out a square. Click any board to replay the position in the full game. The practice PGN leaves out the arrows. The [engine notes](../sources/nimzo-indian-validation.md) flag alternatives, particularly in the loss on [board 23](#danger).",
        "## Guide map",
        "\n".join(
            f"{j}. [{title}](#{title.lower().replace(' ', '-')})"
            for j, (title, _) in enumerate(SECTIONS.values(), 1)
        )
        + "\n8. [Three positions to try again](#three-positions-to-try-again)",
        "## The repertoire in one screen",
        "`1.d4 Nf6 2.c4 e6 3.Nc3 Bb4`",
        "| White’s move or position | Aman’s response | What to check |\n| --- | --- | --- |\n"
        + "\n".join(
            f"| [{pos}](#{items[i - 1]['id']}) | {reply} | {reason} |"
            for i, pos, reply, reason in SHEET
        ),
        "There are two examples each of `4.e3`, `4.Bg5` and `4.Qc2`. Aman played ...e5 in all six games. He captured on c3 in five. In two of those five games White could also have taken back with the queen. If White delays Nc3 or plays a London, you’ll need another plan.",
    ]
    for i, x in enumerate(items, 1):
        if i in SECTIONS:
            title, body = SECTIONS[i]
            parts.extend(["## " + title, body])
        n = x["game"]
        h = games[n].headers
        p = x["ply"]
        nodes = list(games[n].mainline())
        start = nodes[p - 1].board()
        played = [node.move for node in nodes[p : p + len(x["continuation"])]]
        question = f"After {(p + 1) // 2}.{nodes[p - 1].san()}. {x['question']}"
        parts.extend(
            [
                f'<a id="{x["id"]}"></a>',
                f'<a href="{link(n, p)}"><img src="{filename(i, x)}" width="480" alt="Black to move. {escape(question)}"/></a>',
                f"**{i}. {question}** {x['caption']}",
                f"`{san(start.variation_san(played))}` — {x['lesson']}",
                f"[Play lesson {i} on Lichess]({lesson(i)}) · [Game {n}](../sources/nimzo-indian.md#g{n}) · [Replay from here]({link(n, p)}) · [{h['YouTubeVideo'].split(' (')[0]} at {stamp(x['discussion'])}]({clip(x)})",
            ]
        )
        if i in BRIDGES:
            parts.append(BRIDGES[i])
        if i == 4:
            parts.append(
                "**Compare the next move in the two games.**\n\n| White plays | What ...e5 does | Can the knight use c5? |\n| --- | --- | --- |\n| [9.d5](#close) | Keeps the centre closed and threatens ...e4 | Yes. Neither the d5-pawn nor the doubled c-pawns attack c5. |\n| [9.e4](#stop) | Stops White advancing e5 and keeps pressure on d4 | Wait. The d4-pawn still controls c5. |"
            )
    parts.extend(
        [
            "## Three positions to try again",
            "Play Black in these three interactive tests on Lichess. Give a reason for each move. To practise offline, open chapters 31–33 in the [practice PGN](../pgn/nimzo-indian-lichess.pgn).",
            "\n".join(
                f"{j}. [{label}]({lesson(30 + j)}) — {notes[0]} [Full game]({link(n, 2 * num - 1)}) · [Answer](#{slug})"
                for j, ((n, num, label, notes), slug) in enumerate(
                    zip(TESTS, ["close", "order", "fork"]), 1
                )
            ),
            "For the other side of Aman’s Level 4 repertoire see the [Ruy López](ruy-lopez.md). For the switch back to 1...d5 in the next run see [Habits V1 and V2](building-habits-v2-comparison.md#3-black-against-the-queens-pawn).",
        ]
    )
    return "\n\n".join(parts)


def sources():
    a = [
        "# Nimzo-Indian · games and video index",
        f"[Illustrated guide](../guides/nimzo-indian.md) · [Interactive study]({STUDY}) · [One-page sheet](../guides/nimzo-indian-cheat-sheet.pdf) · [Complete games](../pgn/nimzo-indian-games.pgn) · [Repertoire](../pgn/nimzo-indian-repertoire.pgn) · [Practice](../pgn/nimzo-indian-lichess.pgn) · [Validation](nimzo-indian-validation.md)",
        "GM Aman Hambleton played Black as VBKN in the [original Building Chess Habits series on chessbrah EXTRA](https://www.youtube.com/playlist?list=PL8N8j2e7RpPnpqbISqi1SJ9_wrnNU3rEm). These are the six games in the [394-game archive](../pgn/building-habits-v1-games.pgn) with Aman as Black and the exact first moves `1.d4 Nf6 2.c4 e6 3.Nc3 Bb4`. The sample has five wins and one loss. It covers three fourth moves, two games each. The earlier decision to play 1...Nf6 occurred 14 times against 1.d4 at Level 4.",
        "The original collection comes from [SicilianSalad](https://lichess.org/@/SicilianSalad). The full PGN retains moves, clocks, results and archive links. The diagrams link to the corresponding full games in the [speedrun collection](speedrun-results.csv). The introductory links below use the archive’s game markers. The numbered links use the episode transcripts and game scores to locate the relevant passage or play, sometimes a little before or after the move. The questions, annotations and additional lines are editorial. Original videos belong to their respective rights holders.",
        "For the teaching sequence, start at [Part 27, 3:10:54](https://youtu.be/x82SIL6XCHI?t=11454s) for pawn structure, [Part 30, 56:18](https://youtu.be/LBj4zu_aXZg?t=3378s) for the castling cue and [Part 30, 56:45](https://youtu.be/LBj4zu_aXZg?t=3405s) for the bishop and knight comparison. In game 368 the opening discussion [starts before the archive marker](https://youtu.be/QJy3p0TOfQw?t=1031s).",
        "The repertoire chapters replay the opening from move one. The practice chapters start at the decision, with no solution arrows. The last three chapters repeat key decisions with a question at each turn. Play Black in the linked Lichess study or import the practice PGN into your own study.",
    ]
    for n, g in games.items():
        h = g.headers
        a.extend(
            [
                f'<a id="g{n}"></a>',
                f"## Game {n} · {TOPICS[n]}",
                f"{h['Date']} · {h['White']} ({h['WhiteElo']}) vs VBKN ({h['BlackElo']}) · **{h['Result']}** · {h['Opening']}",
                f"[{h['YouTubeVideo']} at {h['YouTubeTimestamp']}]({h['YouTubeURL']}) · [Replay]({urls[n]}) · [Original collection]({h['ChapterURL']})",
                "\n".join(
                    f"- [{i}. {x['question']}](../guides/nimzo-indian.md#{x['id']}) · [{stamp(x['discussion'])}]({clip(x)})"
                    for i, x in enumerate(items, 1)
                    if x["game"] == n
                ),
            ]
        )
    return "\n\n".join(a)


def validation():
    lines = [
        "# Nimzo-Indian · checks and analysis",
        "[Guide](../guides/nimzo-indian.md) · [Game index](nimzo-indian.md) · [Positions](nimzo-indian-positions.json) · [Engine searches](nimzo-indian-engine.json)",
        "Stockfish 18 searched each position twice, first freely and then restricted to Aman’s move. Each pair used a fresh process at default settings and a 420,000-node limit per search. Scores are in centipawns **from Black’s perspective**. A positive number favours Aman. Independent searches can disagree slightly even on the same move. Use these scores to compare moves in one position.",
        "- **Boards 2–5.** The repeatable setup gives White chances. The engine would play ...e5 earlier. After White commits to d5 it favours Black. Compare the score after White’s different ninth move on board 7.\n- **Board 9.** The engine slightly prefers the bishop capture on e4. Aman explains why ...exd4 is easier to calculate than the immediate knight capture.\n- **Board 17.** Both retreats are playable. The engine favours ...Na5. Aman uses ...Nb8 to demonstrate a route to c5.\n- **Board 23.** The major tactical warning. The game continued with Qxe5+. The alternative Bxe5+ exploits the diagonal to h8. The defensive queen trade was better for Black than ...Qf5.\n- **Board 28.** ...c6 challenges the centre immediately. The game illustrates a slower knight route after White allows the position to close.",
        "| Board | Position | Engine | Score | Played | Score |\n| --- | --- | --- | ---: | --- | ---: |\n"
        + "\n".join(
            f"| {i} | [{x['question']}](../guides/nimzo-indian.md#{x['id']}) | `{e['free']['san']}` | {e['free']['score']} | `{e['played']['san']}` | {e['played']['score']} |"
            for i, (x, e) in enumerate(zip(items, engine, strict=True), 1)
        ),
        "Run `python3 scripts/build_nimzo_indian.py --check` with the repository’s Python dependencies to check the source moves, saved engine variations, diagrams, guide lines and exported games. The command uses the saved searches. Add `--pdf` with the print dependencies to verify the sheet.",
    ]
    return "\n\n".join(lines)


def sheet(svgs):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.utils import ImageReader, simpleSplit
    from reportlab.pdfgen.canvas import Canvas
    from resvg_py import svg_to_bytes

    buf = BytesIO()
    _, h = A4
    c = Canvas(buf, pagesize=A4, invariant=True)
    c.setTitle("The Nimzo-Indian | Building Habits Level 4")
    c.setAuthor("Chessbrah Speedrun Opening Guides")
    ink, muted, red, green = "#202e33", "#385363", "#bd401a", "#075e50"
    reg, bold, serif = "Helvetica", "Helvetica-Bold", "Times-Bold"

    def txt(x, y, s, size=10, font=reg, color=ink, end=565, url=None):
        width = c.stringWidth(s, font, size)
        assert x + width <= end + 1, (s, x + width, end)
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(x, h - y, s)
        if url:
            c.linkURL(url, (x, h - y - 3, x + width, h - y + size), thickness=0)

    def rule(y, heavy=False):
        c.setLineWidth(1.1 if heavy else 0.5)
        c.setStrokeColor(ink if heavy else "#9cafa9")
        c.line(30, h - y, 565, h - y)

    txt(30, 30, "CHESSBRAH    /    AMAN HAMBLETON", 9, bold, red)
    txt(373, 30, "BUILDING HABITS     /     LEVEL 4     /     BLACK", 8.5, bold, muted)
    txt(30, 69, "The Nimzo-Indian", 33, serif)
    txt(30, 93, "1.d4 Nf6    2.c4 e6    3.Nc3 Bb4", 14, bold, green)
    txt(
        30,
        113,
        "After the exchange on c3, which white pawn can challenge a knight on c5? Check the d-pawn first.",
        11,
    )
    rule(128, True)
    for x, s in [(30, "POSITION"), (191, "BLACK’S DECISION"), (481, "GAME  /  VIDEO")]:
        txt(x, 146, s, 8.8, bold, red)
    rule(154)
    for j, (num, pos, reply, reason) in enumerate(SHEET):
        y = 168 + 40 * j
        item = items[num - 1]
        txt(30, y, pos, 10, bold, ink, 187)
        txt(191, y, reply, 10.8, bold, ink, 470)
        txt(191, y + 15, reason, 10, reg, muted, 565)
        txt(
            481,
            y,
            f"{item['game']}  /  {stamp(item['discussion'])}",
            9.2,
            bold,
            green,
            565,
            clip(item),
        )
        rule(y + 26, j == 8)
    txt(30, 541, "Three decisions after the pin", 21, serif)
    txt(476, 540, "BLACK TO MOVE", 9, bold, muted)
    for j, (num, label, note) in enumerate(
        [
            (
                3,
                "Trade on c3",
                "Castling released the knight. Here only the b-pawn can recapture.",
            ),
            (
                6,
                "Block on c5",
                "The d-pawn has passed c5. Stop c4, hit the bishop and clear d7.",
            ),
            (
                9,
                "Take on d4 first",
                "Let White repair the c-pawns. After cxd4, the knight takes e4 and attacks g3.",
            ),
        ]
    ):
        x = 30 + 182 * j
        item = items[num - 1]
        im = ImageReader(
            BytesIO(svg_to_bytes(svg_string=svgs[num - 1], width=900, height=900))
        )
        c.drawImage(im, x, h - 723, 171, 171, mask="auto")
        c.linkURL(
            link(item["game"], item["ply"]), (x, h - 723, x + 171, h - 552), thickness=0
        )
        txt(x, 741, label, 10.4, bold, ink, x + 96)
        txt(
            x + 100,
            741,
            f"{item['game']} / {stamp(item['discussion'])}",
            8.3,
            bold,
            green,
            x + 171,
            clip(item),
        )
        lines = simpleSplit(note, reg, 10, 170)
        assert len(lines) <= 3
        for k, s in enumerate(lines):
            txt(x, 757 + k * 12, s, 10, reg, muted, x + 171)
    rule(793)
    txt(
        30,
        806,
        "Select a board to replay the full game on Lichess. Green timestamps open chessbrah EXTRA. Game numbers follow Habits V1.",
        8.7,
        reg,
        muted,
    )
    txt(
        30,
        820,
        "Building Chess Habits, 2021    /    Diagrams via python-chess, Cburnett pieces by Colin M. L. Burnett (GPL-2.0-or-later).",
        8.5,
        reg,
        muted,
    )
    c.showPage()
    c.save()
    return buf.getvalue()


games = {}
urls = {}
items = load("positions")
engine = load("engine")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable validation.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()
    svgs, full = build_games(args.check)
    md = guide()
    verify_notation(md, list(games.values()), full)
    write(f"guides/{NAME}.md", md, args.check)
    write(f"sources/{NAME}.md", sources(), args.check)
    write(f"sources/{NAME}-validation.md", validation(), args.check)
    if args.pdf:
        write(f"guides/{NAME}-cheat-sheet.pdf", sheet(svgs), args.check)
    print(
        "Nimzo-Indian verified: 6 full games, 30 positions, 60 engine lines and 33 practice chapters."
    )


if __name__ == "__main__":
    main()
