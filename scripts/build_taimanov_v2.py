#!/usr/bin/env python3
"""Rebuild the 2026 Taimanov PGNs and boards, or verify them with --check."""
import argparse
import hashlib
import io
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

import chess
import chess.pgn
import chess.svg

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources"
RAW = SOURCE / "taimanov-v2-original-games.pgn"
DIGEST = "a192c25087b2efdd1d6bfe3ba9bbc7b436ebc4681132ac4bb86b9107f2590375"
AUTHOR = "Chessbrah speedrun opening guides"


def read_games(content):
    stream = io.StringIO(content)
    while (game := chess.pgn.read_game(stream)) is not None:
        if game.errors:
            raise ValueError(game.errors)
        yield game


def stamp(t):
    return f"{t // 60}:{t % 60:02}"


def url(row, t):
    assert row["start"] <= t < row["end"]
    return f"https://www.youtube.com/watch?v={row['video']}&t={t}s"


def publish(path, data, check):
    if check:
        if path.read_bytes() != data.encode():
            raise ValueError(f"Rebuild {path}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8")


def verify_tree(original, copy):
    """Check all branches, including their order, comments and clock tags."""
    assert original.move == copy.move and original.comment == copy.comment
    assert original.starting_comment == copy.starting_comment and original.nags == copy.nags
    assert len(original.variations) == len(copy.variations)
    for left, right in zip(original.variations, copy.variations):
        verify_tree(left, right)


def export(games, name, check):
    data = "\n\n".join(g.accept(chess.pgn.StringExporter(columns=None)) for g in games) + "\n"
    restored = list(read_games(data))
    assert len(restored) == len(games)
    for original, copy in zip(games, restored):
        assert original.headers == copy.headers
        verify_tree(original, copy)
    publish(ROOT / "pgn" / f"taimanov-v2-{name}.pgn", data, check)


def annotate(game, row):
    h = game.headers
    assert h["Link"] == row["url"] and h["White"] == row["white"]
    assert h["Black"] == "manovtai" and h["TimeControl"] == "180"
    assert game.end().board().fen() == h["CurrentPosition"]
    start = row["start"]
    label = f"Part {row['part']}, game {row['chapter']}"
    h.update({"Orientation": "black", "ArchiveID": row["id"], "Annotator": AUTHOR, "StudyTopic": row["topic"],
              "YouTubeEpisode": str(row["part"]), "YouTubeChapter": str(row["chapter"]),
              "YouTubeEpisodeURL": "https://www.youtube.com/watch?v=" + row["video"],
              "YouTubeTimestamp": stamp(start), "YouTubeURL": url(row, start),
              "YouTubeLinkType": "chapter-start", "LinkPrecision": "publisher-chapter"})
    game.comment = (f"Aman Hambleton, Taimanov V2. {row['id']} / {row['topic']}. "
                    f"{label} at {stamp(start)} {url(row, start)} "
                    "Move notes are editorial. Board links mark sampled play or review positions.")
    nodes = list(game.mainline())
    clocks = [node.clock() for node in nodes]
    assert len(row["points"]) >= 2 and len(row["comments"]) >= 1
    for ply, text in row["comments"].items():
        assert 1 <= int(ply) <= len(nodes)
        node = nodes[int(ply) - 1]
        node.comment += " " + text
    times = list(row["points"].values())
    assert len(times) == len(set(times))
    for ply, t in row["points"].items():
        if not start <= t < row["end"]:
            raise ValueError(f"{row['id']} ply {ply}: board timestamp {t} outside chapter")
        assert 1 <= int(ply) <= len(nodes) and t % 10 == 0
        node = nodes[int(ply) - 1]
        node.comment += f" Board ~{stamp(t)} https://youtu.be/{row['video']}?t={t}s"
    assert clocks == [node.clock() for node in nodes]


def excerpt(source, row, item, index, check):
    game = chess.pgn.Game()
    for key in ("White", "Black", "Date", "Orientation", "ArchiveID", "YouTubeEpisode", "YouTubeChapter",
                "YouTubeEpisodeURL", "YouTubeURL", "YouTubeTimestamp", "Annotator"):
        game.headers[key] = source.headers[key]
    t = item["teaching"]
    game.headers.update({"Event": item["title"], "Site": "Study excerpt", "Round": str(index),
                         "Result": "*", "SourceURL": row["url"], "TeachingURL": url(row, t),
                         "TeachingTimestamp": stamp(t), "StudyId": item["id"]})
    game.comment = (f"{row['id']} / {row['white']} vs manovtai. "
                    f"Chapter {stamp(row['start'])} {url(row, row['start'])} "
                    f"Discussion ~{stamp(t)} {url(row, t)} "
                    "Recorded excerpt. Side lines and comments are editorial.")
    node = game
    moves = list(source.mainline_moves())
    assert item["ply"] < item["through"] <= len(moves)
    for p, move in enumerate(moves[:item["through"]], 1):
        node = node.add_variation(move)
        node.comment = item["comments"].get(str(p), "")
        if p == item["ply"]:
            pivot = node
            node.comment = item["question"] + f" https://youtu.be/{row['video']}?t={t}s"
    assert all(0 < int(k) <= item["through"] and int(k) != item["ply"] for k in item["comments"])
    for line in item.get("analysis", []):
        branch = pivot
        for san in line["moves"]:
            move = branch.board().parse_san(san)
            branch = branch.variation(move) if branch.has_variation(move) else branch.add_variation(move)
        assert not branch.is_mainline()
        branch.comment = "Analysis. " + line["note"]
    board = pivot.board()
    assert board.turn == chess.BLACK and board.is_valid() and board.fen() == item["fen"]
    render_board(board, item["id"], item["title"], item["arrows"], row["id"], check)
    return game


def render_board(board, name, title, arrows, source, check):
    """Use the original Taimanov guide's Black orientation, size and arrow palette."""
    assert board.is_valid()
    colours = {"G": "#15781bcc", "B": "#003088cc", "R": "#cc3333cc", "Y": "#e6a700cc"}
    marks = []
    for code in arrows:
        mark = chess.svg.Arrow.from_pgn(code)
        mark.color = colours[code[0]]
        marks.append(mark)
    svg = chess.svg.board(board=board, orientation=chess.BLACK, size=480,
                          coordinates=True, arrows=marks)
    cut = svg.index(">") + 1
    desc = (f"<title>{escape(title)}</title><desc>{source}, ply {board.ply()}. {escape(board.fen())}</desc>"
            "<metadata>Generated with python-chess. Cburnett-derived pieces by "
            "Colin M. L. Burnett, GPL-2.0-or-later. See THIRD_PARTY_NOTICES.md.</metadata>")
    publish(ROOT / "guides/assets/taimanov-v2" / (name + ".svg"), svg[:cut] + desc + svg[cut:], check)


# Each guide illustration is anchored to a PGN node. V1 references are model lines.
# Name, source game or V1 study chapter, ply, last move, markings, description.
ILLUSTRATIONS = [
    ("starting-position", "G117", 10, "Qc7", "Ga7a6 Bc7c6 Yd7", "The Taimanov after 5...Qc7"),
    ("rook", "G086", 23, "Bf3", "Gc6e5 Bb7e4 Rf3", "The knight move that opens two lines"),
    ("exchange", "G141", 17, "exd5", "Gc6d5 Be6d5 Yd5", "The b-pawn can recapture on d5"),
    ("battery-finish", "G144", 31, "Ng3", "Bb7e4 Re4g2 Yg3", "The knight blocks its own queen"),
    ("rook-check", "G146", 31, "Qxd6", "Ga2a1 Bb4d6 Rd6", "Check on a1 before taking the queen"),
    ("pivot", "G119", 20, "Ne5", "Re5d3 Ge5c4 Bb5c4", "The e5-knight attacks d3 and eyes c4"),
    ("rook-chase", "G119", 34, "Rxc4", "Bb3a5 Ra5c4 Yc4", "White can chase the rook via a5"),
    ("bowdler", "G045", 7, "Nc3", "Gb7b5 Ba6b5 Rc4", "Gain time against the early bishop"),
    ("convergence", "G121", 9, "cxd4", "Gd7d6 Bd6e5 Re5", "The Alapin and Morra reach the same position"),
    ("ending", "G141", 72, "d4", "Be5d4 Ge5e4 Yd4", "The central pawns advance in the ending"),
    ("promotion", "G098", 84, "e4", "Be4f3 Gf4f3 Yf1", "The e-pawn supports the advance to f3"),
    ("v1-wing", "V1-02", 16, "Bb7", "Gb5b4 Rc3 Yb7", "Original study after 8...Bb7"),
    ("v2-pressure", "G117", 16, "Bb4", "Rb4c3 Bf6e4 Ye4", "V2 after 8...Bb4"),
    ("v1-queen", "V1-02", 18, "Qxc6", "Bb7c6 Rc6e4 Yg2", "Original study after 9...Qxc6"),
    ("v2-pawn", "G141", 12, "bxc6", "Gd7d5 Bc6d5 Yc6", "V2 after 6...bxc6"),
    ("v1-morra", "V1-09", 6, "d3", "Bf1d3 Gb8c6 Yd3", "Original Morra decline after 3...d3"),
    ("v2-morra", "G121", 6, "Nf6", "Rf6e4 Bf6d5 Yd4", "V2 Morra decline after 3...Nf6"),
    ("v1-bind", "V1-06", 10, "Nf6", "Rf6e4 Bf8c5 Yd4", "Original Bind after 5...Nf6"),
    ("v2-bind", "G098", 10, "Bc5", "Rc5d4 Bc6d4 Yg8", "V2 Bind after 5...Bc5"),
    ("v1-jump", "V1-03", 16, "Ng4", "Rg4e3 Be3f4 Bf4c7", "Original English Attack variation after 8...Ng4"),
    ("v2-race", "G146", 16, "b5", "Gb5b4 Rc3 Yf6", "V2 English Attack after 8...b5"),
    ("v1-bb5", "V1-11", 8, "Qc7", "Bc7c6 Rb5c6 Yf4", "Original f4 line after 4...Qc7"),
    ("v2-bb5", "G124", 8, "Nge7", "Be7c6 Ga7a6 Rb5", "V2 after 4...Nge7"),
    ("early-b5", "G130", 9, "Nb5", "Gd7d6 Rb5d6 Yd8", "Early Nb5 with the queen at home"),
    ("cover", "G104", 18, "h5", "Gf6g4 Bh5g4 Yh2", "The h5-pawn supports the jump to g4"),
    ("mate-in-one", "G104", 21, "Ne1", "Rc7h2 Bg4h2 Yf3", "The knight has left f3 and mate follows"),
]


def illustrate_guides(sources, check):
    original = list(read_games((ROOT / "pgn/taimanov-sicilian-repertoire.pgn").read_text()))
    for name, source, ply, san, marks, title in ILLUSTRATIONS:
        if source.startswith("V1-"):
            game = original[int(source[3:]) - 1]
        else:
            game = sources[source][0]
        node = list(game.mainline())[ply - 1]
        if source == "V1-03":  # 8.O-O-O is a variation to 8.f3.
            node = list(game.mainline())[13]
            node = node.variation(node.board().parse_san("O-O-O")).next()
        assert node.ply() == ply and node.san() == san, (source, ply, node.san())
        render_board(node.board(), name, title, marks.split(), source, check)


def verify_examples(sources, studies):
    """Replay tactical continuations printed inside otherwise free-text notes."""
    for game, ply, line in [
        (sources["G084"][0], 24, "13.Nxe5 dxe5"),
        (sources["G107"][0], 24, "13.Bxe4 Qxe4"),
        (studies["queen"], 10, "6.Nf3 b5 7.Bxb5 axb5 8.Qxa8"),
    ]:
        node = list(game.mainline())[ply - 1]
        assert line in node.comment
        board = node.board()
        for san in re.sub(r"\d+\.+", "", line).split():
            board.push_san(san)

    fork = list(sources["G084"][0].mainline())[23].board()
    assert {chess.D3, chess.F3} <= set(fork.attacks(chess.E5))
    assert fork.piece_at(chess.D3) == chess.Piece.from_symbol("Q")
    assert fork.piece_at(chess.F3) == chess.Piece.from_symbol("N")


def verify_searches(sources, items):
    results = json.loads((SOURCE / "taimanov-v2-engine.json").read_text())
    checked = set()
    for row in results["searches"]:
        key = f"G{row['game']:03}"
        game, _ = sources[key]
        moves = list(game.mainline_moves())
        ply = row["ply"]
        board = game.board()
        for move in moves[:ply]:
            board.push(move)
        assert board.fen() == row["fen"] and board.san(moves[ply]) == row["played"]
        for san in re.sub(r"\d+\.+", "", row["pv"]).split():
            board.push_san(san)
        assert (key, ply) not in checked
        checked.add((key, ply))
    for item in items:
        assert all((item["game"], item["ply"] + offset) in checked for offset in (0, 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    if not __debug__:
        parser.error("Run without Python optimization so validation assertions are active.")
    assert hashlib.sha256(RAW.read_bytes()).hexdigest() == DIGEST
    games = list(read_games(RAW.read_text()))
    rows = json.loads((SOURCE / "taimanov-v2-games.json").read_text())
    items = json.loads((SOURCE / "taimanov-v2-positions.json").read_text())
    assert len(rows) == len(games) == len({r["url"] for r in rows}) == 113
    assert len({(r["part"], r["chapter"]) for r in rows}) == 113
    assert len({r["video"] for r in rows}) == 21
    assert sum(len(r["points"]) for r in rows) == 2181
    sources = {}
    for game, row in zip(games, rows):
        annotate(game, row)
        sources[row["id"]] = (game, row)
    assert len(sources) == 113
    assert sum(len(r["comments"]) for r in rows) == 313
    export(games, "games", check)
    # The update must be exactly the tail of the full PGN, in playlist order.
    assert all(row["part"] < 20 for row in rows[:-12])
    assert [(r["part"], r["chapter"]) for r in rows[-12:]] == [
        (part, n) for part, count in [(20, 5), (21, 7)] for n in range(1, count + 1)
    ]
    assert sum(len(r["points"]) for r in rows[-12:]) == 279
    assert sum(len(r["comments"]) for r in rows[-12:]) == 38
    finale = games[-12:]
    # Check the transpositions and replies reported in the comparison guide.
    for ply, expected in [
        (9, {"G098": "Bc5", "G148": "Nf6", "G160": "Bc5"}),
        (13, dict.fromkeys(["G103", "G117", "G118", "G134", "G158"], "Nf6")),
    ]:
        target = list(sources[next(iter(expected))][0].mainline())[ply - 1].board()
        replies = {}
        for key, (game, _) in sources.items():
            nodes = list(game.mainline())
            if len(nodes) > ply and nodes[ply - 1].board().fen().split()[:4] == target.fen().split()[:4]:
                replies[key] = nodes[ply].san()
        assert replies == expected, replies
    export(finale, "episodes-20-21", check)
    assert len(items) == len({item["id"] for item in items}) == 26
    verify_searches(sources, items)
    studies = [excerpt(*sources[item["game"]], item, i, check) for i, item in enumerate(items, 1)]
    verify_examples(sources, {g.headers["StudyId"]: g for g in studies})
    export(studies, "repertoire", check)
    illustrate_guides(sources, check)
    print(f"{len(games)} games, {len(studies)} study chapters and "
          f"{len(items) + len(ILLUSTRATIONS)} diagrams verified.")


if __name__ == "__main__":
    main()
