#!/usr/bin/env python3
"""Audit the published London corpus, excerpt branches, boards and local links."""
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlparse, parse_qs
import xml.etree.ElementTree as ET

import chess
import chess.pgn

from enrich_london_video_links import annotate

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    games = []
    with path.open(encoding="utf-8-sig") as stream:
        while (game := chess.pgn.read_game(stream)) is not None:
            assert not game.errors, (path, game.errors)
            games.append(game)
    return games


def board_at(game, ply):
    board = game.board()
    for move in list(game.mainline_moves())[:ply]:
        board.push(move)
    return board


def svg_pieces(svg):
    """Read actual piece placements, independently of the SVG's FEN metadata."""
    pieces = {}
    for element in ET.fromstring(svg):
        if element.tag.rsplit("}", 1)[-1] != "use":
            continue
        reference = element.attrib.get("href", "")
        match = re.fullmatch(r"#(white|black)-(pawn|knight|bishop|rook|queen|king)", reference)
        if not match:
            continue
        offset = re.fullmatch(r"translate\((\d+), (\d+)\)", element.attrib["transform"])
        assert offset, element.attrib
        x, y = map(int, offset.groups())
        assert (x - 15) % 45 == (y - 15) % 45 == 0
        file, rank = (x - 15) // 45, 7 - (y - 15) // 45
        assert 0 <= file < 8 and 0 <= rank < 8
        square = chess.square(file, rank)
        assert square not in pieces
        piece_type = chess.PIECE_NAMES.index(match[2])
        pieces[square] = chess.Piece(piece_type, match[1] == "white")
    return pieces


def main():
    corpus_path = ROOT / "pgn/london-system-games.pgn"
    corpus = read(corpus_path)
    manifest = json.loads((ROOT / "sources/london-system-positions.json").read_text())
    provenance = json.loads((ROOT / "sources/london-system-games.json").read_text())
    source_path = ROOT / provenance["original_source_pgn"]
    assert hashlib.sha256(source_path.read_bytes()).hexdigest() == provenance["source_corpus_sha256"]
    originals = read(source_path)
    video_links = json.loads((ROOT / "sources/london-system-video-links.json").read_text())
    assert len(originals) == len(video_links["games"]) == 130
    excerpts = read(ROOT / "pgn/london-system-repertoire.pgn")
    assert hashlib.sha256(corpus_path.read_bytes()).hexdigest() == provenance["corpus_sha256"]
    assert len(corpus) == 130 and len(manifest) == len(excerpts) == 22
    for game, original, video, info in zip(corpus, originals, video_links["games"], provenance["games"]):
        assert game.headers["Link"] == info["url"]
        assert game.headers["TimeControl"] == "300"
        assert game.headers["White"].lower() == "systematic"
        assert game.headers["Result"] == info["result"]
        for name, value in original.headers.items():
            assert game.headers[name] == value, (info["game"], name)
        assert list(game.mainline_moves()) == list(original.mainline_moves())
        for node, source_node in zip(game.mainline(), original.mainline()):
            assert source_node.comment in node.comment
            assert node.clock() == source_node.clock()
            assert node.starting_comment == source_node.starting_comment
            assert node.nags >= source_node.nags
        assert video["game"] == info["game"]
        assert video["chesscom_url"] == info["url"]
        assert game.headers["YouTubeURL"] == video["url"]
        assert game.headers["YouTubeEpisode"] == str(video["episode"])
        assert game.headers["LinkPrecision"] == video["precision"] == "game-point"
        assert game.headers["YouTubeLinkType"] == video["link_type"] == "play-or-review"
        assert video["url"] in game.comment
        query = parse_qs(urlparse(video["url"]).query)
        assert query["v"] == [video["video_id"]]
        assert query["t"] == [str(video["second"]) + "s"]
        episode = provenance["videos"][video["episode"] - 1]
        assert video["video_id"] == episode["id"]
        assert 0 <= video["second"] < episode["duration"]
        numbers = list(map(int, game.headers["YouTubeTimestamp"].split(":")))
        seconds = 0
        for number in numbers:
            seconds = seconds * 60 + number
        assert seconds == video["second"]
        board = game.board()
        sans = []
        for move in game.mainline_moves():
            sans.append(board.san(move))
            board.push(move)
        assert hashlib.sha256(" ".join(sans).encode()).hexdigest() == info["moves_sha256"]
    annotate(originals)
    for game, expected in zip(corpus, originals):
        expected.comment = game.comment  # The opening video link was checked above.
        exporter = chess.pgn.StringExporter
        assert game.accept(exporter(headers=False)) == expected.accept(exporter(headers=False))
    guide = (ROOT / "guides/london-system.md").read_text()
    piece_placements = 0
    for item, excerpt in zip(manifest, excerpts):
        source = corpus[item["game"] - 1]
        source_moves = list(source.mainline_moves())
        board = source.board()
        for move in source_moves[:item["ply"]]:
            board.push(move)
        assert board.fen() == item["fen"] and board.is_valid(), item["id"]
        assert excerpt.headers["StudyId"] == item["id"]
        assert excerpt.headers["SourceGame"] == str(item["game"])
        assert excerpt.headers["Result"] == "*"
        for name in ["YouTubeEpisode", "YouTubeURL", "YouTubeEpisodeURL", "YouTubeTimestamp",
                     "YouTubeLinkType", "LinkPrecision"]:
            assert excerpt.headers[name] == source.headers[name]
        assert excerpt.headers["YouTubeURL"] in excerpt.comment
        excerpt_moves = list(excerpt.mainline_moves())
        assert excerpt_moves == source_moves[:len(excerpt_moves)], item["id"]
        svg_path = ROOT / "guides/assets/london-system" / item["diagram"]
        svg = svg_path.read_text()
        ET.fromstring(svg)
        assert item["fen"] in svg and "GPL-2.0-or-later" in svg
        assert svg_pieces(svg) == board.piece_map(), item["id"]
        piece_placements += len(board.piece_map())
        label = re.match(r"After (\d+)(\.\.\.|\.)([A-Za-z0-9=+#-]+)[?!]*:", item["caption"])
        assert label, item["id"]
        number, dots, san = label.groups()
        expected_ply = 2 * (int(number) - 1) + (2 if dots == "..." else 1)
        assert expected_ply == item["ply"], item["id"]
        parent = board.copy()
        last_move = parent.pop()
        assert parent.san(last_move) == san, item["id"]
        assert item["caption"] in guide, item["id"]
        assert f'assets/london-system/{item["diagram"]}' in guide
    # Check all comparison boards against the source scores.
    comparisons = [
        (25, 13, "Bd3", "c4", "compare-bd3.svg"),
        (117, 13, "Bg3", "O-O", "compare-bg3.svg"),
        (57, 6, "e6", "Nd2", "compare-h3-d5.svg"),
        (7, 6, "e6", "h3", "compare-h3-d6.svg"),
        (35, 7, "h3", "Bb7", "compare-h3-dutch-b6.svg"),
        (35, 9, "Nf3", "e6", "compare-h3-dutch-nf3.svg"),
        (1, 8, "Nh5", "Bg5", "compare-h3-nh5-bg5.svg"),
        (30, 10, "Nh5", "Bh2", "compare-h3-nh5-bh2.svg"),
        (62, 7, "h3", "Bg7", "compare-h3-dutch-g6.svg"),
        (42, 12, "cxd4", "exd4", "compare-h3-centre.svg"),
        (46, 12, "Nbd7", "Bh2", "compare-h3-retreat.svg"),
        (89, 8, "e5", "Bh2", "compare-h3-e5.svg"),
        (18, 12, "g5", "Bh2", "compare-h3-g5.svg"),
        (59, 12, "Nc6", "Nb5", "compare-nc3-d5.svg"),
        (63, 6, "Bg7", "e4", "compare-nc3-d6.svg"),
        (59, 13, "Nb5", "e5", "compare-nb5-nc6.svg"),
        (126, 15, "a4", "e6", "compare-nb5-falk-a4.svg"),
        (126, 20, "Qd8", "Nd6+", "compare-nb5-falk-d6.svg"),
    ]
    branches = [
        (56, 14, "O-O e5", "compare-c-pawn-e5.svg"),
        (56, 14, "O-O c5", "compare-c-pawn-c5.svg"),
        (59, 10, "Nb5", "compare-nb5-early.svg"),
        (59, 11, "c5 Nb5", "compare-nb5-c5.svg"),
    ]
    for number, ply, played, reply, filename in comparisons:
        source = corpus[number - 1]
        board = board_at(source, ply - 1)
        board.push_san(played)
        assert board.fen() == board_at(source, ply).fen()
        assert board.san(list(source.mainline_moves())[ply]) == reply
        svg = (ROOT / "guides/assets/london-system" / filename).read_text()
        assert f"assets/london-system/{filename}" in guide
        assert board.fen() in svg and svg_pieces(svg) == board.piece_map()
        piece_placements += len(board.piece_map())
    for number, ply, line, filename in branches:
        board = board_at(corpus[number - 1], ply)
        for san in line.split():
            board.push_san(san)
        svg = (ROOT / "guides/assets/london-system" / filename).read_text()
        assert f"assets/london-system/{filename}" in guide
        assert "Analysis from here" in svg and board.fen() in svg
        assert svg_pieces(svg) == board.piece_map()
        piece_placements += len(board.piece_map())
    for number, capture, recapture in [(25, "Bxf4", "exf4"), (117, "Bxg3", "hxg3")]:
        board = board_at(corpus[number - 1], 13)
        board.push_san(capture)
        board.push_san(recapture)
        assert board.is_valid()
    # Game 56: both breaks attack d4. Check the recommendations after castling first.
    for push, response in [("e5", "c4"), ("c5", "c3")]:
        line = board_at(corpus[55], 14)
        line.push_san("O-O")
        pawn = line.push_san(push)
        assert chess.D4 in line.attacks(pawn.to_square)
        if push == "c5":
            # Compare board, turn and rights. Different move orders reset the clock differently.
            played = line.copy()
            played.push_san("c4")
            assert played.epd() == board_at(corpus[55], 17).epd()
        line.push_san(response)
        if push == "e5":
            assert chess.D5 in line.attacks(chess.C4)
            assert chess.C3 in line.attacks(chess.B1) and not line.piece_at(chess.C3)
        else:
            assert chess.D4 in line.attacks(chess.C3)
            assert line.epd() == board_at(corpus[45], 17).epd()
            line.push_san("cxd4")
            game_46 = line.copy()
            game_46.push_san("exd4")
            assert game_46.epd() == board_at(corpus[45], 19).epd()
            line.push_san("cxd4")
            assert line.piece_at(chess.E3) == chess.Piece(chess.PAWN, chess.WHITE)
    # At move four only the d-pawn differs. Before Nf3 the queen can still take on h5.
    d5, d6 = (board_at(corpus[n - 1], 6) for n in (57, 7))
    assert d5.turn == d6.turn == chess.WHITE
    assert not d5.is_attacked_by(chess.BLACK, chess.E5)
    assert d6.attackers(chess.BLACK, chess.E5) == chess.SquareSet([chess.D6])
    # Compare the two hypothetical replies to ...Nh5 in the position from game 7.
    for moves in ["Nf3 Nh5 Be5 dxe5", "h3 Bd7 Nf3 Nh5 Bh2"]:
        line = d6.copy()
        for san in moves.split():
            line.push_san(san)
    for board, square, move in [(d5, chess.D5, "Nd2"), (d6, chess.D6, "h3")]:
        line = board.copy()
        for san in [move, "Nh5", "Qxh5"]:
            line.push_san(san)
        pawn = board.remove_piece_at(square)
        assert pawn == chess.Piece(chess.PAWN, chess.BLACK)
    assert d5 == d6
    assert chess.H5 in board_at(corpus[56], 13).attacks(chess.D1)
    # Count h2-h3 by White's sixth move, even when the bishop never uses h2.
    early = {}
    for number, game in enumerate(corpus, 1):
        moves = list(game.mainline_moves())
        for ply, move in enumerate(moves[:11], 1):
            if move.uci() == "h2h3":
                board = board_at(game, ply)
                assert board.piece_at(chess.F4) == chess.Piece(chess.BISHOP, chess.WHITE)
                early[number] = ((ply + 1) // 2, board)
    assert {i for i, (turn, _) in early.items() if turn == 4} == {
        6, 7, 20, 35, 37, 42, 46, 56, 62, 87, 89, 93, 94, 95, 101, 113}
    assert {i for i, (turn, _) in early.items() if turn == 5} == {11, 26, 82}
    assert {i for i, (turn, _) in early.items() if turn == 6} == {3, 18, 128}
    assert len(early) == 22
    for square, count in [(chess.D7, 12), (chess.D6, 10)]:
        assert sum(b.piece_at(square) == chess.Piece(chess.PAWN, chess.BLACK)
                   for _, b in early.values()) == count

    def first_bh2(number):
        return next(((n.ply() + 1) // 2 for n in corpus[number - 1].mainline()
                     if n.ply() % 2 and n.san().startswith("Bh2")), None)

    assert {i for i in early if first_bh2(i) is None} == {35, 42, 82, 101, 128}
    assert first_bh2(62) == 13 and first_bh2(94) == 8
    # In the Dutch, ...g6 changes the tactics on h5 even before White plays Nf3.
    for number, ply, moves in [(35, 6, "Nf3 Nh5 Be5"), (35, 7, "Nh5 Qxh5+"),
                               (35, 7, "Bb7 Nf3 Nh5 Bh2"), (62, 7, "Nh5 Bh2"),
                               (62, 7, "Nh5 Qxh5 gxh5"), (18, 12, "Bg3 hxg3")]:
        line = board_at(corpus[number - 1], ply)
        for san in moves.split():
            move = line.parse_san(san)
            assert line.san(move) == san
            line.push(move)
    # In game 35 the moves can be reversed. Nf3 blocks the queen in either order.
    dutch = board_at(corpus[34], 6)
    assert chess.H5 in dutch.attacks(chess.D1)
    for san in ("Nf3", "Bb7", "h3"):
        dutch.push_san(san)
    assert dutch.board_fen() == board_at(corpus[34], 9).board_fen()
    assert chess.H5 not in dutch.attacks(chess.D1)
    for number, ply, retreat in [(1, 8, "Bg5"), (30, 10, "Bh2")]:
        line = board_at(corpus[number - 1], ply)
        assert {chess.F4, chess.G3} <= set(line.attacks(chess.H5))
        assert chess.H5 in line.attacks(chess.G6)
        assert ("Bh2" in {line.san(m) for m in line.legal_moves}) == (retreat == "Bh2")
        line.push_san("Qxh5")
        line.push_san("gxh5")
        assert not line.pieces(chess.QUEEN, chess.WHITE)
    assert board_at(corpus[41], 7) == board_at(corpus[45], 7)
    assert board_at(corpus[86], 9) == board_at(corpus[88], 9)
    # Same position after 5.h4. A pawn on c6 controls b5, a knight on c6 blocks ...c6.
    assert board_at(corpus[29], 9) == board_at(corpus[58], 9)
    assert chess.B5 in board_at(corpus[29], 12).attacks(chess.C6)
    before = board_at(corpus[58], 10)
    before.push_san("Nb5")
    before.push_san("Na6")
    assert chess.C7 in before.attacks(chess.A6)
    before.push_san("Nf3")
    before.push_san("c6")
    assert chess.B5 in before.attacks(chess.C6)
    before.push_san("Nc3")
    # After ...c5, ...Na6 defends the empty fork square but ...c6 is gone.
    alternative = board_at(corpus[58], 11)
    for san in ("c5", "Nb5", "Na6"):
        alternative.push_san(san)
    assert not alternative.piece_at(chess.C7)
    assert alternative.attackers(chess.BLACK, chess.C7) == chess.SquareSet([chess.A6, chess.D8])
    failed_fork = alternative.copy()
    for san in ("Nc7+", "Nxc7", "Bxc7", "Qxc7"):
        failed_fork.push_san(san)
    assert len(failed_fork.pieces(chess.KNIGHT, chess.WHITE)) == 1
    assert len(failed_fork.pieces(chess.BISHOP, chess.WHITE)) == 1
    assert len(failed_fork.pieces(chess.KNIGHT, chess.BLACK)) == 1
    assert len(failed_fork.pieces(chess.BISHOP, chess.BLACK)) == 2
    for san in ("c3", "O-O", "a4"):
        alternative.push_san(san)
    assert chess.D4 in alternative.attacks(chess.C3)
    assert "c6" not in {alternative.san(m) for m in alternative.legal_moves}
    falk = board_at(corpus[125], 15)
    assert corpus[125].headers["Black"] == "falk6464"
    assert falk.attackers(chess.BLACK, chess.B5) == chess.SquareSet([chess.B6, chess.D7])
    for position in (alternative, falk):
        assert position.attackers(chess.WHITE, chess.B5) == chess.SquareSet([chess.F1, chess.A4])
    assert chess.F8 in board_at(corpus[125], 23).attacks(chess.D6)
    after = board_at(corpus[58], 13)
    assert after.attackers(chess.WHITE, chess.C7) == chess.SquareSet([chess.F4, chess.B5])
    assert {"Na6", "c6"}.isdisjoint(after.san(m) for m in after.legal_moves)
    castles = after.copy()
    for san in ("O-O", "Nxc7", "Rb8", "Nb5"):
        castles.push_san(san)
    assert chess.E4 in after.attacks(chess.D5)
    assert chess.C7 not in board_at(corpus[58], 14).attacks(chess.F4)
    assert chess.C7 in board_at(corpus[58], 17).attacks(chess.E5)
    fork = board_at(corpus[58], 19)
    assert fork.is_check() and chess.A8 in fork.attacks(chess.C7)
    recapture = fork.copy()
    for san in ("Qxc7", "Bxc7"):
        recapture.push_san(san)
    assert not recapture.pieces(chess.QUEEN, chess.BLACK)
    # The queen caught the knight in the game. White kept the exchange and a pawn.
    assert list(corpus[58].mainline())[31].san() == "Qxa8"
    material = board_at(corpus[58], 32)
    for colour, expected in [(chess.WHITE, "KQRR" + "P" * 8), (chess.BLACK, "KQRB" + "P" * 7)]:
        assert sorted(piece.symbol().upper() for piece in material.piece_map().values()
                      if piece.color == colour) == sorted(expected)
    centre = board_at(corpus[62], 8)
    assert chess.C7 not in centre.attacks(chess.F4)
    assert chess.E4 not in centre.attacks(chess.D6)
    assert centre.attackers(chess.BLACK, chess.E4) == chess.SquareSet([chess.F6])
    assert centre.attackers(chess.WHITE, chess.E4) == chess.SquareSet([chess.C3])
    for number, start, moves in [(30, 9, "Nh5 Bh2 c6 Be2 Nf6 h5"),
                                 (59, 9, "h5 Nf3 Nc6 Nb5 e5 Nxe5 Nxe5 Bxe5 c6 Nc7+ Kf8 Nxa8"),
                                 (126, 9, "Nf6 Nb5 Na6 c3 Bd7 a4 e6 Nf3 Nh5 a5 Qd8 Nd6+ Bxd6 Bxd6"),
                                 (35, 7, "Bb7 Nf3 e6 Be2 Be7 c4 d6 Nc3"),
                                 (117, 6, "c3 Nc6 Nd2 e6 Ngf3 Bd6 Bg3 O-O Bd3 a6 Ne5 Qc7 f4"),
                                 (56, 12, "Be2 Nbd7 c4 c5 O-O"),
                                 (42, 7, "d5 Nf3 c5 c3 cxd4 exd4"),
                                 (46, 7, "O-O Nf3 d6 c3 Nbd7 Bh2 Re8 Be2 c5 O-O cxd4 exd4"),
                                 (89, 5, "Nbd7 h3 e5 Bh2"), (18, 10, "h3 g5 Bh2"),
                                 (63, 6, "e4 Nf6 Qd2 h6 O-O-O"),
                                 (57, 6, "Nd2 Bd6 Ngf3 Nh5 Be5 Bxe5 Nxe5"),
                                 (7, 6, "h3 Bd7 Nf3 Bc6"), (7, 16, "Bh2 e5"),
                                 (26, 8, "h3"), (26, 17, "d6 O-O Nbd7 Bh2 e5"),
                                 (6, 6, "h3 e5 Bh2")]:
        nodes = list(corpus[number - 1].mainline())
        assert [n.san() for n in nodes[start:start + len(moves.split())]] == moves.split(), number
    # In game 42 the knight reaches e5. In game 117 both f3 and f4 clear for the pawn.
    assert list(corpus[41].mainline())[26].san() == "Ne5"
    attack_setup = board_at(corpus[116], 18)
    assert attack_setup.piece_at(chess.G3) == chess.Piece(chess.BISHOP, chess.WHITE)
    assert attack_setup.piece_at(chess.E5) == chess.Piece(chess.KNIGHT, chess.WHITE)
    attack_setup.push_san("f4")
    assert chess.E5 in attack_setup.attacks(chess.F4)
    # In game 38 the trade happened, and the h1-rook took on h7 after the queens came off.
    attack = list(corpus[37].mainline())
    assert [node.san() for node in attack[12:15]] == ["Bg3", "Bxg3", "hxg3"]
    assert not attack[22].board().queens
    assert attack[44].move.uci() == "h1h7" and attack[44].san() == "Rxh7+"
    assert attack[48].san() == "Rdh1" and attack[-1].san() == "Rh8+"
    # Check both examples of the Part 11 choice, plus all transpositions at move seven.
    assert board_at(corpus[65], 13).fen() == board_at(corpus[85], 13).fen()
    for number, move, answer in [(66, "Qc7", "Bxd6"), (86, "Nc6", "Bg3")]:
        assert [node.san() for node in list(corpus[number - 1].mainline())[13:15]] == [move, answer]
    target = board_at(corpus[116], 12).fen().split()[:4]
    choices = {i: list(g.mainline())[12].san() for i, g in enumerate(corpus, 1)
               if board_at(g, 12).fen().split()[:4] == target}
    assert choices == {117: "Bg3", 118: "Bg3", 125: "Bg3"}
    tactical_lines = json.loads((ROOT / "sources/london-system-tactical-lines.json").read_text())
    endings = {}
    for line in tactical_lines:
        board = board_at(corpus[line["game"] - 1], line["source_ply"])
        for san in line["moves"]:
            board.push_san(san)
            assert board.is_valid(), line["id"]
        endings[line["id"]] = board
    # Check material, repetition and pawn-structure statements, not only legal SAN.
    board = endings["nb5-c4"]
    assert len(board.pieces(chess.KNIGHT, chess.BLACK)) == len(board.pieces(chess.KNIGHT, chess.WHITE)) + 1
    assert len(board.pieces(chess.PAWN, chess.WHITE)) == len(board.pieces(chess.PAWN, chess.BLACK)) + 1
    for piece_type in [chess.BISHOP, chess.ROOK, chess.QUEEN]:
        assert len(board.pieces(piece_type, chess.WHITE)) == len(board.pieces(piece_type, chess.BLACK))
    assert endings["queen-chase-repetition"].is_repetition(3)
    board = board_at(corpus[38], 20)
    board.push_san("Qh5+")
    assert len(list(board.legal_moves)) == 1
    assert endings["greek-gift-mate"].is_checkmate()
    board = endings["isolated-d4"]
    assert board.piece_at(chess.D4) == chess.Piece(chess.PAWN, chess.WHITE)
    assert not (board.pieces_mask(chess.PAWN, chess.WHITE) & (chess.BB_FILE_C | chess.BB_FILE_E))
    board = endings["protected-not-passed"]
    assert board.piece_at(chess.D4) == chess.Piece(chess.PAWN, chess.BLACK)
    assert board.piece_at(chess.C2) == chess.Piece(chess.PAWN, chess.WHITE)
    assert board.piece_at(chess.C3) == chess.Piece(chess.KNIGHT, chess.WHITE)
    assert chess.C3 not in [m.to_square for m in board.legal_moves if m.from_square == chess.C2]
    for board, file in [(endings["recapture-d4"], 4), (endings["queens-exchanged"], 0),
                        (board_at(corpus[13], 15), 7)]:
        mask = chess.BB_FILES[file]
        assert not (board.pieces_mask(chess.PAWN, chess.WHITE) & mask)
        assert board.pieces_mask(chess.PAWN, chess.BLACK) & mask
    review = json.loads((ROOT / "sources/london-system-second-review.json").read_text())
    assert review["source_sha256"] == provenance["source_corpus_sha256"]
    assert len(review["results"]) == len({x["id"] for x in review["results"]}) == 40
    engine_pv_moves = 0
    for result in review["results"]:
        board = board_at(corpus[result["game"] - 1], result["ply"])
        assert board.fen() == result["fen"], result["id"]
        assert result["nodes"] >= result["node_limit"] or result["mate"] is not None
        if result["root_san"]:
            assert board.parse_san(result["pv"][0]) == board.parse_san(result["root_san"])
        for san in result["pv"]:
            board.push_san(san)
            assert board.is_valid(), result["id"]
            engine_pv_moves += 1
    game_count = move_count = 0
    for path in sorted(ROOT.rglob("*.pgn")):
        for game in read(path):
            game_count += 1
            stack = [game]
            while stack:
                node = stack.pop()
                board = node.board()
                assert board.is_valid(), (path, game.headers)
                for child in node.variations:
                    assert child.move in board.legal_moves, (path, child.move)
                    move_count += 1
                    stack.append(child)
    files = [ROOT / p for p in ["README.md", "guides/london-system.md",
             "sources/london-system.md", "sources/london-system-validation.md"]]
    local_links = video_times = prose_lines = 0
    for path in files:
        text = path.read_text()
        for link in re.findall(r'\]\(([^\s)]+)\)', text) + re.findall(r'src="([^"]+)"', text):
            if link.startswith("https:"):
                query = parse_qs(urlparse(link).query)
                if "v" in query and "t" in query:
                    duration = next((v["duration"] for v in provenance["videos"] if v["id"] == query["v"][0]), None)
                    if duration is not None:
                        assert 0 <= int(query["t"][0].rstrip("s")) < duration, link
                        video_times += 1
                continue
            rel, anchor = urlparse(link).path, urlparse(link).fragment
            target = (path.parent / unquote(rel)).resolve() if rel else path
            assert target.exists(), (path, link)
            if anchor and target.suffix == ".md":
                headings = re.findall(r"^#{1,6} (.+)$", target.read_text(), re.M)
                anchors = {re.sub(r"[^\w\- ]", "", h.lower().replace("`", "")).replace(" ", "-") for h in headings}
                assert unquote(anchor) in anchors, (path, link)
            local_links += 1
        if path.name == "london-system.md":
            for literal in re.findall(r"`([^`]+)`", text):
                if not literal.startswith("1."):
                    continue
                board = chess.Board()
                line = re.sub(r"\d+\.(?:\.\.|…)?", " ", literal)
                for token in line.split():
                    board.push_san(token.rstrip("?!"))
                quoted_moves = board.move_stack
                assert any(list(game.mainline_moves())[:len(quoted_moves)] == quoted_moves for game in corpus), literal
                prose_lines += 1
    comparison_count = len(comparisons) + len(branches)
    print(json.dumps(dict(corpus_games=len(corpus), diagrams=len(manifest) + comparison_count,
          comparison_boards=comparison_count, early_h3_games=len(early), excerpts=len(excerpts),
          repository_games_and_chapters=game_count, legal_moves_including_variations=move_count,
          local_links=local_links, bounded_video_timestamps=video_times,
          complete_initial_position_prose_lines=prose_lines,
          svg_piece_placements=piece_placements, exact_caption_move_labels=len(manifest),
          contextual_tactical_lines=len(tactical_lines), reviewed_engine_searches=len(review["results"]),
          legal_engine_pv_moves=engine_pv_moves, games_with_video_links=len(corpus),
          excerpts_with_video_links=len(excerpts), original_game_data_preserved=len(originals)), indent=2))


if __name__ == "__main__":
    main()
