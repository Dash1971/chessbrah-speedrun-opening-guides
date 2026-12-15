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
DIGEST = "474565384b058b19cf11a7b3c6ad94e3d2de8d6e58104148ac4bd880989240b3"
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
    svg = chess.svg.board(board=board, orientation=chess.BLACK, size=420, coordinates=True,
                          arrows=[chess.svg.Arrow.from_pgn(a) for a in item["arrows"]],
                          lastmove=board.peek(), check=board.king(board.turn) if board.is_check() else None)
    cut = svg.index(">") + 1
    desc = (f"<title>{escape(item['title'])}</title><desc>{escape(item['question'])} "
            f"{row['id']}, ply {item['ply']}. {escape(board.fen())}</desc>"
            "<metadata>Generated with python-chess. Cburnett-derived pieces by "
            "Colin M. L. Burnett, GPL-2.0-or-later. See THIRD_PARTY_NOTICES.md.</metadata>")
    publish(ROOT / "guides/assets/taimanov-v2" / (item["id"] + ".svg"), svg[:cut] + desc + svg[cut:], check)
    return game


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
    assert len(rows) == len(games) == len({r["url"] for r in rows}) == 101
    assert len({(r["part"], r["chapter"]) for r in rows}) == 101
    assert len({r["video"] for r in rows}) == 19
    assert sum(len(r["points"]) for r in rows) == 1902
    sources = {}
    for game, row in zip(games, rows):
        annotate(game, row)
        sources[row["id"]] = (game, row)
    assert len(sources) == 101
    assert sum(len(r["comments"]) for r in rows) == 275
    export(games, "games", check)
    assert len(items) == len({item["id"] for item in items}) == 23
    verify_searches(sources, items)
    studies = [excerpt(*sources[item["game"]], item, i, check) for i, item in enumerate(items, 1)]
    verify_examples(sources, {g.headers["StudyId"]: g for g in studies})
    export(studies, "repertoire", check)
    print(f"{len(games)} games, {len(studies)} study chapters and diagrams verified.")


if __name__ == "__main__":
    main()
