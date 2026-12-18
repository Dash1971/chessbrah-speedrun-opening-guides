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
    episodes = set()
    previous = (0, 0)
    points = 0
    notes = variations = glyphs = annotated = 0
    for group, count in [("games", 84), ("additional-games", 21)]:
        subset = list(games(f"pgn/taimanov-v1-{group}.pgn"))
        assert len(subset) == count
        for number, game in enumerate(subset, 1):
            h = game.headers
            source = remaining.pop(h["Link"])
            for key in ("White", "Black", "WhiteElo", "BlackElo", "Date", "Result", "Termination"):
                assert h[key] == source.headers[key], (number, key)
            nodes = list(game.mainline())
            assert [(n.move, n.clock()) for n in nodes] == [(n.move, n.clock()) for n in source.mainline()]
            count = 0
            for node in tree(game):
                if node is game:
                    continue
                variations += int(node.starts_variation())
                glyphs += len(node.nags)
                text = re.sub(r"\[%[^\]]+\]", "", node.comment)
                text = re.sub(r"Around [0-9:]+ https://youtu\.be/\S+", "", text)
                count += int(bool(text.strip()))
            annotated += int(count > 0)
            notes += count
            if group == "additional-games":
                assert "youtu" not in str(game)
                continue
            episode = int(h["ChapterName"].split()[2])
            assert h["ChapterName"].startswith(f"{number:03}  Ep {episode} | ")
            episodes.add(episode)
            info = videos[episode - 1]
            assert h["Link"] in index and h["YouTubeURL"] in index
            assert URL.fullmatch(h["YouTubeURL"]) and h["YouTubeURL"] in game.comment
            for node in [game, *nodes]:
                for video, seconds in URL.findall(node.comment):
                    assert video == info["video"] and int(seconds) < info["duration_seconds"]
                    assert (episode, int(seconds)) > previous, (number, previous)
                    previous = (episode, int(seconds))
                    points += int(node is not game)
    assert not remaining and episodes == set(range(1, 21)) and points == 297
    assert (notes, annotated, variations, glyphs) == (255, 44, 73, 10), (notes, annotated, variations, glyphs)
    print("Verified 84 filmed games, 21 additional games and 297 move links across 20 episodes.")


if __name__ == "__main__":
    main()
