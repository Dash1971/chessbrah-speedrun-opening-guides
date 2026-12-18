"""Verify both V1 subsets against the Chess.com scores and video inventory."""

import json
from pathlib import Path
import re

import chess.pgn

ROOT = Path(__file__).resolve().parents[1]
URL = re.compile(r"https://youtu\.be/([\w-]{11})\?t=(\d+)s")


def games(path):
    with (ROOT / path).open(encoding="utf-8") as f:
        while (game := chess.pgn.read_game(f)) is not None:
            assert not game.errors and game.headers["Black"].lower() == "vonamiat"
            assert list(game.mainline_moves())[1].uci() == "c7c5"
            yield game


def tree(node):
    yield node
    for child in node.variations:
        yield from tree(child)


def main():
    videos = json.loads((ROOT / "sources/taimanov-v1-videos.json").read_text())
    assert [v["episode"] for v in videos] == list(range(1, 21))
    original = list(games("sources/taimanov-v1-original-games.pgn"))
    remaining = {g.headers["Link"]: g for g in original}
    assert len(original) == len(remaining) == 105
    index = (ROOT / "sources/taimanov-v1.md").read_text()
    rows = [line.strip("| ").split(" | ") for line in index.splitlines()
            if re.match(r"^\| \d+ \|", line)]
    assert len(rows) == 84
    episodes = set()
    previous = (0, 0)
    notes = variations = glyphs = annotated = 0
    for group, expected_games in [("games", 84), ("additional-games", 21)]:
        subset = list(games(f"pgn/taimanov-v1-{group}.pgn"))
        assert len(subset) == expected_games
        for number, game in enumerate(subset, 1):
            h = game.headers
            source = remaining.pop(h["Link"])
            for key in ("White", "Black", "WhiteElo", "BlackElo", "Date", "Result", "Termination"):
                assert h[key] == source.headers[key], (number, key)
            nodes = list(game.mainline())
            assert [(n.move, n.clock()) for n in nodes] == [(n.move, n.clock()) for n in source.mainline()]
            assert h["CurrentPosition"].split()[:4] == game.end().board().fen(en_passant="fen").split()[:4], number
            count = 0
            for node in tree(game):
                if node is game:
                    continue
                variations += int(node.starts_variation())
                glyphs += len(node.nags)
                text = re.sub(r"\[%[^\]]+\]", "", node.comment)
                assert "youtu" not in (node.comment + node.starting_comment).lower()
                count += int(bool(text.strip()))
            annotated += int(count > 0)
            notes += count
            if group == "additional-games":
                assert "youtu" not in str(game)
                continue
            episode = int(h["YouTubeEpisode"])
            assert h["ChapterName"] == f"{number:03}  Ep {episode} | {h['White']} ({h['WhiteElo']})", number
            assert h["Orientation"] == "black"
            episodes.add(episode)
            info = videos[episode - 1]
            assert URL.fullmatch(h["YouTubeURL"]) and h["YouTubeURL"] in game.comment
            assert game.comment.count("youtu") == 1
            video, seconds = URL.fullmatch(h["YouTubeURL"]).groups()
            assert video == info["video"] and int(seconds) < info["duration_seconds"]
            stamp = f"{int(seconds) // 60}:{int(seconds) % 60:02}"
            assert h["YouTubeTimestamp"] == stamp
            opening = game.board().variation_san([n.move for n in nodes[:6]])
            assert rows[number - 1] == [
                str(number), str(episode), f"[{stamp}]({h['YouTubeURL']})",
                f"[{h['White']}]({h['Link']})", h["WhiteElo"], f"`{opening}`", h["Result"],
            ], (number, rows[number - 1])
            assert (episode, int(seconds)) > previous, (number, previous)
            previous = (episode, int(seconds))
    assert not remaining and episodes == set(range(1, 21))
    assert (notes, annotated, variations, glyphs) == (255, 44, 73, 10), (notes, annotated, variations, glyphs)
    print("Verified 84 filmed games, 21 additional games and 84 opening links across 20 episodes.")


if __name__ == "__main__":
    main()
