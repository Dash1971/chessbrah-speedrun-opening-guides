#!/usr/bin/env python3
"""Build the Ruy López guide assets, or compare them using --check."""
import argparse
import io
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

import chess
import chess.pgn
import chess.svg

ROOT = Path(__file__).resolve().parents[1]
NAME = "ruy-lopez"
SOURCE = ROOT / "sources"
STUDY = "https://lichess.org/study/g42PJebG"


def read_pgn(text):
    stream = io.StringIO(text)
    games = []
    while (game := chess.pgn.read_game(stream)) is not None:
        if game.errors:
            raise ValueError(game.errors)
        games.append(game)
    return games


def load(kind):
    return json.loads((SOURCE / f"{NAME}-{kind}.json").read_text(encoding="utf-8"))


def publish(path, text, check):
    if check:
        if path.read_bytes() != text.encode("utf-8"):
            raise ValueError(f"Stale asset {path}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))


def stamp(t):
    return (f"{t // 3600}:" if t >= 3600 else "") + f"{t // 60 % 60:02}:{t % 60:02}"


def video(game, t):
    key = game.headers["YouTubeURL"].split("v=")[1].split("&")[0]
    return f"https://youtu.be/{key}?t={t}s"


def export(games, key, check):
    text = "\n\n".join(g.accept(chess.pgn.StringExporter(columns=None)) for g in games) + "\n"
    for before, after in zip(games, read_pgn(text), strict=True):
        assert before.headers == after.headers and str(before) == str(after)
    publish(ROOT / "pgn" / f"{NAME}-{key}.pgn", text, check)


def annotate(game, row):
    h = game.headers
    assert "VBKN" in (h["White"], h["Black"])
    h["ArchiveID"] = f"G{row['game']:03}"
    h["Orientation"] = "white"
    h["Topic"] = row["topic"]
    h["ChapterName"] = h["ArchiveID"] + " | " + row["topic"]
    # Preserve the original collection credit in the source index. Editorial
    # comments should belong to the person importing them into a new study.
    h.pop("Annotator", None)
    h.pop("StudyName", None)
    game.comment = (f"{h['ArchiveID']} / {row['topic']}. Aman played "
                    f"{'White' if h['White'] == 'VBKN' else 'Black'}. "
                    f"{h['YouTubeVideo']} at {h['YouTubeTimestamp']} {h['YouTubeURL']}")
    nodes = list(game.mainline())
    for ply, text in row["notes"].items():
        assert 1 <= int(ply) <= len(nodes)
        nodes[int(ply) - 1].comment += " " + text


def diagram(item, board, check):
    colors = {"G": "#15781bcc", "B": "#003088cc", "R": "#cc3333cc", "Y": "#e6a700cc"}
    arrows = []
    for code in item["arrows"]:
        arrow = chess.svg.Arrow.from_pgn(code)
        arrow.color = colors[code[0]]
        arrows.append(arrow)
    svg = chess.svg.board(board, orientation=chess.WHITE, coordinates=True, size=480,
                          arrows=arrows, lastmove=board.peek(),
                          check=board.king(board.turn) if board.is_check() else None)
    cut = svg.index(">") + 1
    meta = (f"<title>{escape(item['question'])}</title><desc>{escape(item['caption'])} "
            f"G{item['game']:03}, ply {item['ply']}. {board.fen()}</desc>"
            "<metadata>Generated with python-chess. Cburnett-derived pieces by "
            "Colin M. L. Burnett, GPL-2.0-or-later. See THIRD_PARTY_NOTICES.md.</metadata>")
    publish(ROOT / "guides" / "assets" / NAME / item["diagram"], svg[:cut] + meta + svg[cut:], check)


def excerpt(source, item, engine, number, check):
    game = chess.pgn.Game()
    for field in ("Date", "White", "Black", "ArchiveID", "Orientation"):
        game.headers[field] = source.headers[field]
    t = item["discussion"]
    game.headers.update(Event=item["question"], Site=source.headers["ChapterURL"],
                        Round=str(number), ChapterName=f"{number:02}  {item['question']}",
                        YouTubeVideo=source.headers["YouTubeVideo"], YouTubeURL=video(source, t),
                        YouTubeTimestamp=stamp(t), LinkPrecision="Teaching passage")
    side = "White" if game.headers["White"] == "VBKN" else "Black"
    game.comment = (f"Game {item['game']}. Aman played {side}. "
                    f"{game.headers['YouTubeVideo']} near {stamp(t)} {video(source, t)}")
    moves = list(source.mainline_moves())
    pivot = item["ply"]
    node = game
    for ply, move in enumerate(moves[:pivot], 1):
        node = node.add_variation(move)
    board = node.board()
    assert board.is_valid() and board.turn == chess.WHITE
    assert board.fen() == item["fen"] == engine["fen"] and item["id"] == engine["id"]
    assert engine["played"] == item["continuation"][0] == board.san(moves[pivot])
    assert item["arrows"][0] == "G" + moves[pivot].uci()
    diagram(item, board, check)
    node.comment = item["question"]
    node.set_arrows([chess.svg.Arrow.from_pgn(a) for a in item["arrows"]])
    for n, san in enumerate(item["continuation"], pivot):
        assert board.san(moves[n]) == san
        node = node.add_variation(moves[n])
        board.push(moves[n])
        if n == pivot:
            node.comment = item["caption"]
    if node.ply() > pivot + 1:
        node.comment = item["lesson"]
    else:
        node.comment += " " + item["lesson"]
    for line in item.get("analysis", []):
        branch = game
        for move in moves[:line["ply"]]:
            branch = branch.variation(move)
        for san in line["moves"]:
            move = branch.board().parse_san(san)
            assert branch.board().san(move) == san
            branch = branch.add_variation(move)
        assert not branch.is_mainline(), line
        branch.comment = "Analysis. " + line["comment"]
    return game


def verify_study(games):
    study = read_pgn((ROOT / "pgn" / f"{NAME}-lichess.pgn").read_text(encoding="utf-8"))
    assert len(study) == 34
    by_url = {game.headers["ChapterURL"]: game for game in games}
    turns = 0
    for i, chapter in enumerate(study, 1):
        h = chapter.headers
        assert h["Orientation"] == "white" and "Annotator" not in h
        assert h["ChapterName"].startswith(f"{i:02} ")
        original = by_url[h["Site"]]
        assert original.headers["White"] == h["White"]
        assert original.headers["Black"] == h["Black"] and original.headers["Date"] == h["Date"]
        assert h["Video"] in chapter.end().comment
        assert h["Video"].partition("?")[0] == video(original, 0).partition("?")[0]
        moves = list(original.mainline_moves())
        board = original.board()
        for move in moves[:chapter.board().ply()]:
            board.push(move)
        for node in [chapter, *chapter.mainline()]:
            assert node.comment and node.board().fen() == board.fen()
            if i >= 32 and board.turn == chess.WHITE:
                assert not node.arrows()
            if node.variations:
                move = moves[board.ply()]
                assert node.next().move == move
                for alt in node.variations[1:]:
                    assert alt.comment and board.is_legal(alt.move)
                for arrow in node.arrows():
                    if arrow.color == "green":
                        assert arrow.tail == move.from_square and arrow.head == move.to_square
                turns += int(board.turn == chess.WHITE)
                board.push(move)
        assert board.turn == chess.BLACK
    assert turns == 139


def verify_notation(guide, games, chapters):
    """Match numbered inline examples, including sidelines, to canonical SAN at that ply."""
    positions = {}
    for game in games + chapters:
        stack = [(game, game.board())]
        while stack:
            node, board = stack.pop()
            for child in node.variations:
                key = (board.ply(), board.san(child.move))
                positions.setdefault(key, []).append(child)
                after = board.copy(stack=False)
                after.push(child.move)
                stack.append((child, after))
    for example in re.findall(r"`(\d+\.[^`\n]+)`", guide):
        number, dots = re.match(r"(\d+)(\.+)", example).groups()
        ply = 2 * (int(number) - 1) + int(dots == "...")
        moves = re.sub(r"\d+\.+", "", example).replace("?", "").split()
        candidates = positions.get((ply, moves[0]), [])
        for san in moves[1:]:
            candidates = [child for parent in candidates for child in parent.variations
                          if child.san() == san]
        if not candidates:
            raise ValueError(f"Unmatched guide line: {example}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    rows, items, engine = load("games"), load("positions"), load("engine")
    archive = read_pgn((ROOT / "pgn/building-habits-v1-games.pgn").read_text(encoding="utf-8"))
    assert len(archive) == 394
    games = {i: g for i, g in enumerate(archive, 1) if g.headers["Opening"].startswith("Ruy Lopez")}
    assert list(games) == [row["game"] for row in rows] and len(games) == 26
    assert sum(g.headers["White"] == "VBKN" for g in games.values()) == 7
    clocks = [[n.clock() for n in g.mainline()] for g in games.values()]
    for row in rows:
        annotate(games[row["game"]], row)
    assert len(items) == len({x["diagram"] for x in items}) == 30
    chapters = []
    for i, (item, record) in enumerate(zip(items, engine, strict=True), 1):
        game = games[item["game"]]
        chapters.append(excerpt(game, item, record, i, check))
        moves = list(game.mainline())
        pivot = item["ply"]
        moves[pivot].comment += " " + item["caption"] + " " + video(game, item["discussion"])
        moves[pivot + len(item["continuation"]) - 1].comment += " " + item["lesson"]
    assert clocks == [[n.clock() for n in g.mainline()] for g in games.values()]
    scores = list(games.values())
    export(scores, "games", check)
    export(chapters, "repertoire", check)
    verify_study(scores)
    if check:
        guide = (ROOT / "guides" / f"{NAME}.md").read_text(encoding="utf-8")
        index = (SOURCE / f"{NAME}.md").read_text(encoding="utf-8")
        assert STUDY in guide
        verify_notation(guide, scores, chapters)
        for item in items:
            assert guide.count(f"assets/{NAME}/{item['diagram']}") == 1
            assert video(games[item["game"]], item["discussion"]) in guide
        for game in scores:
            assert game.headers["ChapterURL"] in index and game.headers["YouTubeURL"] in index
    print("26 complete games, 30 annotated positions and 34 interactive lessons verified.")


if __name__ == "__main__":
    main()
