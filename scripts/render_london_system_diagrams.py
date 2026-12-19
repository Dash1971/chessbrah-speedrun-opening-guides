#!/usr/bin/env python3
"""Render game-derived boards and annotated excerpts for the London guide."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

import chess
import chess.pgn
import chess.svg

ROOT = Path(__file__).resolve().parents[1]


COMPARISON = [
    dict(game=25, ply=13, diagram="compare-bd3.svg", arrows=["Yb8", "Ge3f4"],
         title="7.Bd3 against mblaoc", caption="White would meet ...Bxf4 with exf4."),
    dict(game=117, ply=13, diagram="compare-bg3.svg", arrows=["Yc6", "Gh2g3"],
         title="7.Bg3 against Gionabaldo2", caption="White would meet ...Bxg3 with hxg3."),
    dict(game=57, ply=6, diagram="compare-h3-d5.svg", arrows=["Yd5", "Gb1d2", "Bf4e5"],
         title="With ...d5, Aman plays 4.Nd2", caption="The bishop can later meet ...Nh5 with Be5."),
    dict(game=7, ply=6, diagram="compare-h3-d6.svg", arrows=["Yd6", "Gh2h3", "Rd6e5"],
         title="With ...d6, Aman plays 4.h3", caption="Black controls e5, so White frees h2."),
    dict(game=59, ply=12, diagram="compare-nc3-d5.svg", arrows=["Yd5", "Bf4c7", "Gc3b5"],
         title="With ...d5, Aman plays 7.Nb5", caption="The knight joins the bishop in attacking c7."),
    dict(game=63, ply=6, diagram="compare-nc3-d6.svg", arrows=["Yd6", "Bc3e4", "Ge2e4"],
         title="With ...d6, Aman plays 4.e4", caption="The knight on c3 defends the new central pawn."),
]


def read_games(path):
    games = []
    with path.open(encoding="utf-8-sig") as stream:
        while (game := chess.pgn.read_game(stream)) is not None:
            if game.errors:
                raise ValueError((path, game.errors))
            games.append(game)
    return games


def render_board(output, item, board):
    svg = chess.svg.board(board=board, orientation=chess.WHITE, size=480,
                          coordinates=True,
                          arrows=[chess.svg.Arrow.from_pgn(a) for a in item["arrows"]],
                          check=board.king(board.turn) if board.is_check() else None,
                          lastmove=board.peek() if board.move_stack else None)
    cut = svg.index(">") + 1
    notice = (f"<title>{escape(item['title'])}</title><desc>{escape(item['caption'])} "
              f"Source game {item['game']}, ply {item['ply']}. {escape(board.fen())}</desc>"
              "<metadata>Generated with python-chess. Cburnett-derived pieces by "
              "Colin M. L. Burnett, GPL-2.0-or-later. See THIRD_PARTY_NOTICES.md.</metadata>")
    (output / item["diagram"]).write_text(svg[:cut] + notice + svg[cut:], encoding="utf-8")


def main():
    games = read_games(ROOT / "pgn/london-system-games.pgn")
    items = json.loads((ROOT / "sources/london-system-positions.json").read_text())
    output = ROOT / "guides/assets/london-system"
    output.mkdir(parents=True, exist_ok=True)
    chapters = []
    for index, item in enumerate(items, 1):
        source = games[item["game"] - 1]
        game = chess.pgn.Game()
        game.headers.update({"Event": item["title"], "Site": "Study excerpt",
                             "Date": source.headers["Date"], "Round": str(index),
                             "White": source.headers["White"], "Black": source.headers["Black"],
                             "Result": "*", "SourceGame": str(item["game"]),
                             "SourceURL": source.headers["Link"], "StudyId": item["id"],
                             "Annotator": "Chessbrah speedrun opening guides"})
        for name in ["YouTubeEpisode", "YouTubeURL", "YouTubeEpisodeURL", "YouTubeTimestamp",
                     "YouTubeLinkType", "LinkPrecision"]:
            if name in source.headers:
                game.headers[name] = source.headers[name]
        game.comment = ("Editorial study excerpt from Aman Hambleton's London series. "
                        "The video handle was systemplayer; the recovered archive uses systematic. "
                        "Result * marks an excerpt, not a change to the actual game result. "
                        "Comments and analysis variations are editorial. " + source.headers["Link"] + " " + source.comment)
        node = game
        for ply, move in enumerate(list(source.mainline_moves())[:item["ply"]], 1):
            node = node.add_main_variation(move)
            node.comment = item["comments"].get(str(ply), "")
        board = node.board()
        assert board.is_valid() and board.fen() == item["fen"], item["id"]
        recorded = node
        for san in item.get("continuation", []):
            recorded = recorded.add_main_variation(recorded.board().parse_san(san))
        if recorded is not node:
            recorded.comment = "Recorded continuation. See the complete corpus for the rest of the game and its actual result."
        for line in item.get("analysis", []):
            branch = node
            for san in line["moves"]:
                move = branch.board().parse_san(san)
                branch = next((child for child in branch.variations if child.move == move), None) or branch.add_variation(move)
            branch.comment += " Editorial analysis: " + line["comment"]
        chapters.append(str(game))
        render_board(output, item, board)
    # Render the comparisons separately so the study PGN keeps its 22 chapters.
    for item in COMPARISON:
        node = list(games[item["game"] - 1].mainline())[item["ply"] - 1]
        render_board(output, item, node.board())
    (ROOT / "pgn/london-system-repertoire.pgn").write_text("\n\n".join(chapters) + "\n", encoding="utf-8")
    print(f"Rendered {len(items)} study boards and annotated excerpts, plus {len(COMPARISON)} comparison boards.")


if __name__ == "__main__":
    main()
