#!/usr/bin/env python3
"""Build the King's Indian Defense guide assets, or compare them using --check."""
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
NAME = "kings-indian-defense"
SOURCE = ROOT / "sources"
STUDY = "https://lichess.org/study/BL5xxc3A"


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
    return f"{t // 60}:{t % 60:02}"


def video(row, t):
    return f"https://youtu.be/{row['board']['video']}?t={t}s"


def export(games, key, check):
    text = "\n\n".join(g.accept(chess.pgn.StringExporter(columns=None)) for g in games) + "\n"
    for before, after in zip(games, read_pgn(text), strict=True):
        assert before.headers == after.headers and str(before) == str(after)
    publish(ROOT / "pgn" / f"{NAME}-{key}.pgn", text, check)


def annotate(game, row):
    h = game.headers
    assert h["White"] == row["white"] and h["Black"] == "speedonly"
    assert h["TimeControl"] == "300"
    nodes = list(game.mainline())
    clocks = [node.clock() for node in nodes]
    h.update(ArchiveID=f"G{row['game']:03}", Orientation="black", SourceURL=row["url"],
             LichessURL=row["replay"], Topic=row["topic"])
    game.comment = f"{h['ArchiveID']} / {row['topic']}. {row['url']}"
    if row["board"]:
        point = row["board"]
        t = point["seconds"]
        assert point["samples"] >= 4 and point["ply"] >= 12 and t % 10 == 0
        h.update(YouTubeEpisode=str(point["part"]), YouTubeURL=video(row, t),
                 YouTubeTimestamp=stamp(t), LinkPrecision="Approximate board sample")
        link = f"Part {point['part']}, board near {stamp(t)} {video(row, t)}"
        game.comment += " " + link
        nodes[point["ply"] - 1].comment += " " + link
    else:
        game.comment += " No verified video match. Replay " + row["replay"]
    for ply, text in row["notes"].items():
        assert 1 <= int(ply) <= len(nodes)
        nodes[int(ply) - 1].comment += " " + text
    assert clocks == [node.clock() for node in nodes]


def diagram(item, board, check):
    colors = {"G": "#15781bcc", "B": "#003088cc", "R": "#cc3333cc", "Y": "#e6a700cc"}
    arrows = []
    for code in item["arrows"]:
        arrow = chess.svg.Arrow.from_pgn(code)
        arrow.color = colors[code[0]]
        arrows.append(arrow)
    svg = chess.svg.board(board, orientation=chess.BLACK, coordinates=True, size=480,
                          arrows=arrows, lastmove=board.peek(),
                          check=board.king(board.turn) if board.is_check() else None)
    cut = svg.index(">") + 1
    meta = (f"<title>{escape(item['title'])}</title><desc>{escape(item['caption'])} "
            f"G{item['game']:03}, ply {item['ply']}. {board.fen()}</desc>"
            "<metadata>Generated with python-chess. Cburnett-derived pieces by "
            "Colin M. L. Burnett, GPL-2.0-or-later. See THIRD_PARTY_NOTICES.md.</metadata>")
    publish(ROOT / "guides" / "assets" / NAME / item["diagram"], svg[:cut] + meta + svg[cut:], check)


def excerpt(source, row, item, engine, number, check):
    game = chess.pgn.Game()
    for field in ("Date", "White", "Black", "ArchiveID", "Orientation", "SourceURL", "LichessURL"):
        game.headers[field] = source.headers[field]
    game.headers.update(Event=item["title"], Site="Study excerpt", Round=str(number),
                        ChapterName=item["title"], StudyId=item["id"])
    game.comment = f"Game {item['game']} against {row['white']}. Recorded excerpt. {row['url']}"
    if item["discussion"] is not None:
        t = item["discussion"]
        game.headers.update(YouTubeEpisode=str(row["board"]["part"]), YouTubeURL=video(row, t),
                            YouTubeTimestamp=stamp(t), LinkPrecision="Teaching passage")
        game.comment += f" Part {row['board']['part']} near {stamp(t)} {video(row, t)}"
    else:
        game.comment += " Archive example. " + row["replay"]
    moves = list(source.mainline_moves())
    pivot = item["ply"]
    node = game
    for ply, move in enumerate(moves[:pivot], 1):
        node = node.add_variation(move)
        node.comment = row["notes"].get(str(ply), "")
    board = node.board()
    assert board.is_valid() and board.turn == chess.BLACK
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
        assert not branch.is_mainline()
        branch.comment = "Analysis. " + line["comment"]
    return game


def verify_study(games):
    study = read_pgn((ROOT / "pgn" / f"{NAME}-lichess.pgn").read_text(encoding="utf-8"))
    assert len(study) == 48
    by_url = {game.headers["SourceURL"]: game for game in games}
    turns = 0
    for i, chapter in enumerate(study, 1):
        h = chapter.headers
        assert h["Orientation"] == "black" and "Annotator" not in h
        assert h["ChapterName"].startswith(f"{i:02} ")
        original = by_url[h["Site"]]
        assert original.headers["White"] == h["White"]
        assert original.headers["Black"] == h["Black"] and original.headers["Date"] == h["Date"]
        assert h["Video"] in chapter.end().comment
        assert h["Video"].partition("?")[0] == original.headers["YouTubeURL"].partition("?")[0]
        moves = list(original.mainline_moves())
        board = original.board()
        for move in moves[:chapter.board().ply()]:
            board.push(move)
        for node in [chapter, *chapter.mainline()]:
            assert node.comment and node.board().fen() == board.fen()
            if i >= 43:
                assert not node.arrows()
            if node.variations:
                move = moves[board.ply()]
                assert node.next().move == move
                for alt in node.variations[1:]:
                    assert alt.comment and board.is_legal(alt.move)
                for arrow in node.arrows():
                    if arrow.color == "green":
                        assert arrow.tail == move.from_square and arrow.head == move.to_square
                turns += int(board.turn == chess.BLACK)
                board.push(move)
        assert board.turn == chess.WHITE
    assert turns == 186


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
        raise RuntimeError("Run without -O so the position and source checks stay enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    rows, items, engine = load("games"), load("positions"), load("engine")
    games = read_pgn((SOURCE / f"{NAME}-original-games.pgn").read_text(encoding="utf-8"))
    assert len(games) == len({x["url"] for x in rows}) == 86
    assert sum(bool(row["board"]) for row in rows) == 46
    assert len(items) == len({x["diagram"] for x in items}) == 29
    for i, (g, row) in enumerate(zip(games, rows, strict=True), 1):
        assert row["game"] == i
        annotate(g, row)
    for item in items:
        game = games[item["game"] - 1]
        node = list(game.mainline())[item["ply"] + len(item["continuation"]) - 1]
        node.comment = (node.comment + " " + item["lesson"]).strip()
        if item["discussion"] is not None:
            row = rows[item["game"] - 1]
            node.comment += " Discussion " + video(row, item["discussion"])
    export(games, "games", check)
    chapters = []
    for i, (item, record) in enumerate(zip(items, engine, strict=True), 1):
        k = item["game"] - 1
        chapters.append(excerpt(games[k], rows[k], item, record, i, check))
    export(chapters, "repertoire", check)
    verify_study(games)
    if check:
        guide = (ROOT / "guides" / f"{NAME}.md").read_text(encoding="utf-8")
        index = (SOURCE / f"{NAME}.md").read_text(encoding="utf-8")
        assert STUDY in guide
        verify_notation(guide, games, chapters)
        for item in items:
            assert guide.count(f"assets/{NAME}/{item['diagram']}") == 1
            if item["discussion"] is not None:
                assert video(rows[item["game"] - 1], item["discussion"]) in guide
        for row in rows:
            assert row["url"] in index and row["replay"] in index
            if row["board"]:
                assert video(row, row["board"]["seconds"]) in index
    print("86 full games, 29 diagrams and excerpts, 48 interactive lessons verified.")


if __name__ == "__main__":
    main()
