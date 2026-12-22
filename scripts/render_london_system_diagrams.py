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
    dict(game=35, ply=7, diagram="compare-h3-dutch-b6.svg", arrows=["Bd1h5", "Yf3"],
         title="4.h3 against blacklisted8", caption="The queen covers h5 until Nf3. The bishop can then retreat to h2."),
    dict(game=35, ply=9, diagram="compare-h3-dutch-nf3.svg", arrows=["Bd1f3", "Yf3", "Gf4h2"],
         title="5.Nf3 against blacklisted8", caption="The knight blocks the queen’s path to h5. The bishop has h2."),
    dict(game=1, ply=8, diagram="compare-h3-nh5-bg5.svg", arrows=["Rg6h5", "Yh2", "Gf4g5"],
         title="4...Nh5 against aziz4ab", caption="The pawn on g6 protects the knight. Aman plays 5.Bg5."),
    dict(game=30, ply=10, diagram="compare-h3-nh5-bh2.svg", arrows=["Rg6h5", "Yh4", "Gf4h2"],
         title="5...Nh5 against jrmalcovich2017", caption="The advance to h4 freed h2. Aman plays 6.Bh2."),
    dict(game=62, ply=7, diagram="compare-h3-dutch-g6.svg", arrows=["Rg6h5", "Gf4h2", "Yg6"],
         title="4.h3 against Ahirsa1953", caption="The g6-pawn guards h5. White has Bh2 available."),
    dict(game=42, ply=12, diagram="compare-h3-centre.svg", arrows=["Yd5", "Ge3d4"],
         title="After 6...cxd4 against clevs1103", caption="Aman recaptures on d4 and keeps the bishop on f4."),
    dict(game=46, ply=12, diagram="compare-h3-retreat.svg", arrows=["Yd6", "Re7e5", "Gf4h2"],
         title="After 6...Nbd7 against ThAnt82", caption="Aman plays Bh2 before Black can push the e-pawn."),
    dict(game=89, ply=8, diagram="compare-h3-e5.svg", arrows=["Re5f4", "Gf4h2"],
         title="After 4...e5 against chikoverde", caption="The e-pawn attacks the bishop. White plays 5.Bh2."),
    dict(game=18, ply=12, diagram="compare-h3-g5.svg", arrows=["Rh4g3", "Gf4h2", "Yg5"],
         title="After 6...g5 against TulioVAB", caption="Black controls g3, but the bishop can pass through it to h2."),
    dict(game=59, ply=12, diagram="compare-nc3-d5.svg", arrows=["Yd5", "Bf4c7", "Gc3b5"],
         title="With ...d5, Aman plays 7.Nb5", caption="The knight joins the bishop in attacking c7."),
    dict(game=63, ply=6, diagram="compare-nc3-d6.svg", arrows=["Yd6", "Bc3e4", "Ge2e4"],
         title="With ...d6, Aman plays 4.e4", caption="The knight on c3 defends the new central pawn."),
    dict(game=59, ply=10, line="Nb5", diagram="compare-nb5-early.svg", arrows=["Rb8a6", "Bc7c6"],
         title="Analysis after 6.Nb5", caption="Black can defend c7 with ...Na6 and chase the knight with ...c6."),
    dict(game=59, ply=13, diagram="compare-nb5-nc6.svg", arrows=["Yc6", "Gb5c7"],
         title="Game 59 after 7.Nb5", caption="The knight on c6 rules out both ...Na6 and ...c6."),
    dict(game=59, ply=11, line="c5 Nb5", diagram="compare-nb5-c5.svg", arrows=["Rb8a6", "Yc5"],
         title="Analysis after 6...c5 7.Nb5", caption="Black still has ...Na6, but the pawn has passed c6."),
    dict(game=126, ply=15, diagram="compare-nb5-falk-a4.svg", arrows=["Bf1b5", "Ga4b5"],
         title="8.a4 against falk6464", caption="The bishop on f1 and pawn on a4 defend b5."),
    dict(game=126, ply=20, diagram="compare-nb5-falk-d6.svg", arrows=["Bf4d6", "Gb5d6"],
         title="After 10...Qd8 against falk6464", caption="White can play Nd6+ with support from the f4-bishop."),
    dict(game=56, ply=14, line="O-O e5", diagram="compare-c-pawn-e5.svg", arrows=["Gc2c4"],
         title="Analysis after 8.O-O e5", caption="9.c4 controls d5 and leaves c3 for the knight."),
    dict(game=56, ply=14, line="O-O c5", diagram="compare-c-pawn-c5.svg", arrows=["Gc2c3"],
         title="Analysis after 8.O-O c5", caption="9.c3 supports d4 so White can prepare e4."),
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
    branch = f" Analysis from here: {item['line']}." if "line" in item else ""
    notice = (f"<title>{escape(item['title'])}</title><desc>{escape(item['caption'])} "
              f"Source game {item['game']}, ply {item['ply']}.{escape(branch)} {escape(board.fen())}</desc>"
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
        board = node.board()
        for san in item.get("line", "").split():
            board.push_san(san)
        render_board(output, item, board)
    (ROOT / "pgn/london-system-repertoire.pgn").write_text("\n\n".join(chapters) + "\n", encoding="utf-8")
    print(f"Rendered {len(items)} study boards and annotated excerpts, plus {len(COMPARISON)} comparison boards.")


if __name__ == "__main__":
    main()
