#!/usr/bin/env python3
"""Check the full games against the results report and package one PGN per run."""

import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import chess.pgn

from build_speedrun_results import read_data

ROOT = Path(__file__).resolve().parents[1]
PGN = ROOT / "pgn"
ARCHIVE = PGN / "chessbrah-speedruns.zip"

# Explicit selection keeps exercises and thematic subsets out of the download.
COLLECTIONS = {
    "Building Habits V1": "building-habits-v1",
    "Building Habits V2": "building-habits-v2",
    "Colle-Zukertort": "colle-zukertort",
    "English": "english-opening",
    "Eric’s 1.e4": "eric-e4",
    "Eric’s Bird’s Opening": "eric-bird",
    "Eric’s Caro-Kann": "eric-caro-kann",
    "Eric’s Hippo": "eric-hippo",
    "French Defense": "french-defense",
    "King’s Indian Attack": "kings-indian-attack",
    "King’s Indian Defense": "kings-indian-defense",
    "London System": "london-system",
    "Norwegian Rat": "norwegian-rat",
    "Philidor as Black": "philidor-black",
    "Philidor as White": "philidor-white",
    "Polish / Orangutan": "polish-opening",
    "Queen’s Gambit": "queens-gambit",
    "Stonewall as Black": "stonewall-defense",
    "Stonewall as White": "stonewall-attack",
    "Taimanov V1": "taimanov-v1",
    "Taimanov V2": "taimanov-v2",
}


VIDEO_TIME = re.compile(
    r"(?:youtu\.be/|youtube\.com/watch\?v=)([\w-]{11})"
    r"[^\s]*?[?&]t=(\d+)s?\b"
)


def check_video(game, where):
    """The header is for PGN readers. Lichess displays the opening comment."""
    header = VIDEO_TIME.search(game.headers.get("YouTubeURL", ""))
    comment = VIDEO_TIME.search(game.comment)
    if header or comment:
        assert header and comment and header.groups() == comment.groups(), where
    if where[0] in {"Building Habits V1", "Building Habits V2"}:
        assert header, where
    return bool(header)


def check_game(game, row):
    where = row["collection"], row["game"]
    assert game and not game.errors, where
    h = game.headers
    side = row["side"]
    other = "Black" if side == "White" else "White"
    opponent = row["opponent"]
    # The Chess.com archive has the newer username for the third filmed game.
    if where == ("Taimanov V1", "3") and opponent == "BiShoP_BeBoP":
        opponent = "PawnStopsCastle"
    assert h[side].casefold() == row["runner"].casefold(), where
    assert h[other].casefold() == opponent.casefold(), where
    assert h["Date"].replace(".", "-") == row["date"], where
    assert h[side + "Elo"] == row["rating"], where
    expected = {"D": "1/2-1/2", "W": "1-0", "L": "0-1"}
    if side == "Black":
        expected["W"], expected["L"] = expected["L"], expected["W"]
    assert h["Result"] == expected[row["outcome"]], where
    moves = tuple(game.mainline_moves())
    assert game.board() == chess.Board(), where
    # Chess.com recorded White resigning before either side played a move.
    if where == ("Norwegian Rat", "3"):
        assert not moves and h["Termination"] == "dennorskrotte won by resignation"
    else:
        assert moves, where
    return h["Date"], h["White"].casefold(), h["Black"].casefold(), moves


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    args = parser.parse_args()
    runs, _ = read_data()
    assert runs.keys() == COLLECTIONS.keys()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    files, seen = [], set()
    timed = 0
    for name, slug in COLLECTIONS.items():
        path = PGN / f"{slug}-games.pgn"
        files.append(path)
        assert (
            f"| {name} | {len(runs[name])} | [Download PGN](pgn/{path.name}?raw=1)"
            in readme
        ), name
        with path.open(encoding="utf-8-sig") as stream:
            for row in runs[name]:
                game = chess.pgn.read_game(stream)
                key = check_game(game, row)
                timed += check_video(game, (name, row["game"]))
                assert key not in seen, (name, row["game"])
                seen.add(key)
            assert chess.pgn.read_game(stream) is None, name
    assert len(seen) == 3499
    print(f"{timed:,} games have matching timestamps in the header and opening comment.")
    if not args.check:
        with ZipFile(ARCHIVE, "w") as archive:
            for path in files:
                archive.writestr(
                    ZipInfo(path.name), path.read_bytes(), ZIP_DEFLATED, compresslevel=9
                )
    with ZipFile(ARCHIVE) as archive:
        assert archive.namelist() == [path.name for path in files]
        for path in files:
            assert archive.read(path.name) == path.read_bytes(), path
    print(f"Verified {len(seen):,} games in {len(files)} PGNs and {ARCHIVE.name}.")


if __name__ == "__main__":
    main()
