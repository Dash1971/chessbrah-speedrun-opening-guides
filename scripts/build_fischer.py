#!/usr/bin/env python3
"""Rebuild the Fischer guides, diagrams and study PGNs from the full games and lesson notes."""
import argparse
from html import escape
import io
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import chess
import chess.pgn
import chess.svg

ROOT = Path(__file__).resolve().parents[1]
SERIES = 'https://www.youtube.com/playlist?list=PLkxRMn8Tms4v5j4hyw6xTHWxJuaU3ADiZ'
# Game numbers are the playlist numbers, even where the opening is reached by transposition.
GUIDES = {
    'ruy-lopez': ([6, 8, 10, 29, 33, 36, 38, 47, 51, 56, 60], 15),
    'najdorf': ([4, 9, 12, 14, 15, 17, 35, 40, 42, 43, 55], 19),
    'kings-indian-defense': ([3, 7, 21, 22, 28, 30, 57, 59], 10),
}


def write(path, text, check):
    if check:
        if path.read_bytes() != text.encode():
            raise ValueError(f'Stale output: {path}')
    else:
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(text, encoding='utf-8')


def parse(text):
    stream = io.StringIO(text)
    while game := chess.pgn.read_game(stream):
        assert not game.errors
        assert game.comment.count('https://youtu.be/') == 1
        assert game.headers['Video'] in game.comment
        assert all('youtu.be/' not in n.comment for n in game.mainline())
        yield game


def get_data(slug):
    name = 'fischer-' + slug
    data = json.loads((ROOT / f'sources/{name}-positions.json').read_text())
    games = list(parse((ROOT / f'pgn/{name}-games.pgn').read_text()))
    assert [int(g.headers['GameNumber']) for g in games] == GUIDES[slug][0]
    for game in games:
        h = game.headers
        assert 'Fischer' in h[h['Orientation'].title()]
        assert h['VideoChannel'] == 'MVP Chess' and h['Result'] != '*'
        assert re.fullmatch(r'https://youtu.be/[\w-]{11}\?t=\d+s', h['Video'])
        if slug == 'najdorf':
            assert [n.san() for n in list(game.mainline())[:10]] == 'e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6'.split()
        elif slug == 'ruy-lopez':
            assert [n.san() for n in list(game.mainline())[:5]] == 'e4 e5 Nf3 Nc6 Bb5'.split()
    return name, data, {int(g.headers['GameNumber']): g for g in games}


def video(h):
    seconds = int(h['Video'].split('=')[-1][:-1])
    return f"{seconds // 60}:{seconds % 60:02}"


def render(board, move, item, check, path):
    colors = dict(G='#15781bcc', B='#003088cc', R='#cc3333cc', Y='#e6a700cc')
    arrows = []
    for code in item['marks'] + ['G' + move.uci()]:
        arrow = chess.svg.Arrow.from_pgn(code)
        arrow.color = colors[code[0]]
        arrows.append(arrow)
    svg = chess.svg.board(board, orientation=board.turn, size=480, arrows=arrows,
                          coordinates=True, lastmove=board.peek() if board.move_stack else None,
                          check=board.king(board.turn) if board.is_check() else None)
    cut = svg.index('>') + 1
    extra = (f"<title>{escape(item['question'])}</title>"
             f"<desc>Game {item['game']}, ply {board.ply()}. {board.fen()} {escape(item['answer'])}</desc>"
             "<metadata>Generated with python-chess. Cburnett-derived pieces by Colin M. L. Burnett, "
             "GPL-2.0-or-later. See THIRD_PARTY_NOTICES.md.</metadata>")
    svg = svg[:cut] + extra + svg[cut:]
    # Check the rendered coordinates as well as the position in the description.
    pieces = {}
    for tag in ET.fromstring(svg):
        ref = tag.get('href', '')
        if re.fullmatch('#(white|black)-(king|queen|rook|bishop|knight|pawn)', ref):
            x, y = map(int, re.findall(r'\d+', tag.get('transform')))
            file, rank = (x - 15) // 45, 7 - (y - 15) // 45
            sq = chess.square(file, rank) if board.turn else chess.square(7-file, 7-rank)
            side, kind = ref[1:].split('-')
            pieces[sq] = chess.Piece(chess.PIECE_NAMES.index(kind), side == 'white')
    assert pieces == board.piece_map()
    write(path, svg, check)


def lesson(game, item, num, searches):
    h = game.headers
    ply = 2 * (item['move'] - 1) + int(h['Orientation'] == 'black')
    moves = list(game.mainline_moves())
    chapter = chess.pgn.Game()
    chapter.headers.update(h)
    chapter.headers.update(Event=item['question'], ChapterName=f"{num:02}  {item['question']}",
                           Round=str(num), Result='*', DecisionPly=str(ply))
    chapter.comment = game.comment
    node = chapter
    for m in moves[:ply]:
        node = node.add_variation(m)
    board = node.board()
    assert board.turn == (h['Orientation'] == 'white')
    key = f"{item['game']}.{item['move']}"
    top, played = searches[key]
    for entry in (top, played):
        san = entry[1]
        probe = board.copy()
        for token in re.sub(r'\d+\.+', '', san).split():
            probe.push_san(token)
        if entry is played:
            assert probe.move_stack[ply] == moves[ply]
    node.comment += (' ' if node.comment else '') + item['question']
    end = node
    stop = item.get('throughPly', min(ply + 7, len(moves)))
    assert ply < stop <= len(moves)
    for m in moves[ply:stop]:
        end = end.add_variation(m)
    answer = node.variations[0]
    answer.comment = item['answer']
    answer.set_arrows([chess.svg.Arrow.from_pgn(a) for a in item['marks']])
    if 'alternative' in item:
        branch = node
        for token in item['alternative'].split():
            move = branch.board().parse_san(token)
            if branch is end and branch.ply() == len(moves):
                # An illustrative continuation after a resignation is not part of the score.
                branch.comment += ' The score ends here. The following moves are analysis.'
            branch = branch.variation(move) if branch.has_variation(move) else branch.add_variation(move)
        branch.comment += ' Analysis · ' + item['comment']
    return board, moves[ply], chapter


def build(slug, check):
    name, d, games = get_data(slug)
    searches = json.loads((ROOT / f'sources/{name}-engine.json').read_text())['positions']
    items = [item for sec in d['sections'] for item in sec['boards']]
    assert set(games) == {i['game'] for i in items}
    assert set(searches) == {f"{i['game']}.{i['move']}" for i in items}
    assert len(items) == len(searches)
    for number, *_ in d['rows'] + d['tests']:
        assert 1 <= number <= len(items)
    pair = GUIDES[slug][1]
    title = d['title'] + ', as Bobby Fischer Played It'
    guide = [f'# {title}', f"**Fischer as {d['side']} · {len(games)} games from the [MVP Chess series]({SERIES})**",
             d['lead'], f'[One-page cheat sheet]({name}-cheat-sheet.pdf) · '
             f'[{len(items)} annotated positions](../pgn/{name}-repertoire.pgn) · '
             f'[{len(games)} complete games](../pgn/{name}-games.pgn) · [Games and videos](../sources/{name}.md)',
             'Play from Fischer’s side. Green shows his move, blue shows support or a route, red marks a threat and gold highlights a square. '
             'Video links start at the opening of each game. Use the move numbers to find the position.',
             '## Guide map', '\n'.join(f"{j}. [{s['heading']}](#section-{j})" for j, s in enumerate(d['sections'], 1)) +
             '\n\n[Three positions to try again](#practice)', '## The repertoire in one screen', '`' + d['start'] + '`',
             '| Position | Fischer’s decision | What to check |\n| --- | --- | --- |\n' +
             '\n'.join(f'| {cue} | [{move}](#board-{n}) | {reason} |' for n, cue, move, reason in d['rows'])]
    sources = [f"# {d['title']} · games and videos", f"[Illustrated guide](../guides/{name}.md) · "
               f"[Complete scores](../pgn/{name}-games.pgn) · [Study lines](../pgn/{name}-repertoire.pgn)",
               f"Game numbers and video chapters follow the [MVP Chess playlist]({SERIES}). Move scores were checked against "
               "[PGN Mentor’s Fischer archive](https://www.pgnmentor.com/files.html). Dates and event names follow the study collection. "
               "Each timestamp opens the first chapter covering play. Individual diagrams are identified by game and move. "
               "The questions, diagrams and commentary are original. No book annotations are reproduced.",
               "The selection is limited to this series. It illustrates Fischer’s decisions in these games, including the positions where an engine prefers another move. "
               "Each excerpt starts from move one and ends with *. Analysis beyond a recorded finish is labelled.",
               "| Game | Opponent | Event | Fischer | Result | MVP Chess | Boards |\n| --- | --- | --- | --- | --- | --- | --- |"]
    if slug == 'kings-indian-defense':
        sources.insert(-1, 'Game 59 is a related fianchetto setup without c4. Games 3, 7 and 28 begin with the English.')
    chapters, positions, examples, audit = [], [], [], []
    for idx, sec in enumerate(d['sections'], 1):
        guide.extend([f'<a id="section-{idx}"></a>\n\n## ' + sec['heading'], sec['intro']])
        for item in sec['boards']:
            n = len(chapters) + 1
            game = games[item['game']]
            h = game.headers
            board, move, chapter = lesson(game, item, n, searches)
            chapters.append(chapter)
            positions.append(board)
            file = f'assets/{name}/diagram-{n:02}.svg'
            render(board, move, item, check, ROOT / 'guides' / file)
            san = str(board.fullmove_number) + ('.' if board.turn else '...') + board.san(move)
            who = h['ChapterName'].split()[1]
            player = who + ' · ' if n in (pair, pair+1) else ''
            label = f"{n}. {player}{h['Orientation'].title()} to move"
            caption = f"<strong>{san}.</strong> {escape(item['answer'])}"
            url = f"../sources/{name}.md#g{item['game']}"
            links = f"""<a href="{url}">Game {item['game']}</a> · <a href="{h['Video']}">MVP Chess {video(h)}</a>"""
            img = f"""<img src="{file}" alt="{label}. {escape(item['question'])}" width="{390 if n in (pair,pair+1) else 480}"/>"""
            anchor = f'<a id="board-{n}"></a>'
            previous = max(0, (board.ply() // 2 - 3) * 2)
            if n > 1 and items[n-2]['game'] == item['game'] and n != pair:
                previous = positions[-2].ply()
            start = chess.Board()
            for step in board.move_stack[:previous]:
                start.push(step)
            sequence = start.variation_san(board.move_stack[previous:])
            if n == pair:
                left = (label, item['question'], img, caption, links, sequence)
                guide.append(anchor)
            elif n == pair+1:
                guide.extend([anchor, f'| **{left[0]}** | **{label}** |\n| :---: | :---: |\n'
                              f"| `{left[5]}` | `{sequence}` |\n| {left[1]} | {item['question']} |\n| {left[2]} | {img} |\n"
                              f"| {left[3]} | {caption} |\n| {left[4]} | {links} |"])
                if slug != 'ruy-lopez':
                    assert positions[-1] == positions[-2]
            else:
                guide.extend([anchor, f"**{who}** · `{sequence}`", f"""<div>
  {img}
  <p><strong>{label}. {escape(item['question'])}</strong> {caption} {links}</p>
</div>"""])
            if 'alternative' in item and n not in (pair, pair+1):
                line = board.copy()
                moves = [line.push_san(token) for token in item['alternative'].split()]
                guide.append(f"**Analysis** · `{board.variation_san(moves)}` {item['comment']}")
            key = f"{item['game']}.{item['move']}"
            a, b = searches[key]
            audit.append(f"| [{n}](../guides/{name}.md#board-{n}) | {item['game']} | {san} | {a[1]} | {a[0]} | {b[0]} |")
            examples.append(f"[{n}](../guides/{name}.md#board-{n})")
        if 'note' in sec:
            guide.append(sec['note'])
    for i, game in games.items():
        h = game.headers
        refs = ', '.join(ex for ex, item in zip(examples, items) if item['game'] == i)
        event = h['Event'].replace(' ol (Men) fin-A', ' Olympiad, Final A')
        event = re.sub(r' ol \(Men\) qual-([A-Z])', r' Olympiad, Group \1', event)
        year = h['Date'][:4]
        if year not in event:
            event += ' ' + year
        sources[-1] += (f'\n| <a id="g{i}"></a>{i} | {h["ChapterName"].split()[1]} | {event} | '
                        f'{h["Orientation"].title()} | {h["Result"]} | [{video(h)}]({h["Video"]}) | {refs} |')
    sources.extend(['## Position checks', f'Stockfish 18, one thread, 64 MiB hash. For each position the hash was cleared, then two searches ran at 220,000 nodes each, first unrestricted and then restricted to Fischer’s move. '
                    f'Scores are in centipawns from Fischer’s side. Small differences in either direction are search noise. '
                    f'The lines are analysis. [Recorded searches]({name}-engine.json) · [Lesson notes]({name}-positions.json)',
                    '| Board | Game | Played | Engine line | Free | Played move only |\n| --- | --- | --- | --- | ---: | ---: |\n' + '\n'.join(audit)])
    guide.append('<a id="practice"></a>\n\n## Three positions to try again')
    for n, q, answer in d['tests']:
        guide.append(f'<details>\n<summary>Board {n} · {escape(q)}</summary>\n\n{answer} [Return to the board](#board-{n})\n\n</details>')
    guide.append(f'[Watch MVP Chess]({SERIES}) · [Sources and engine checks](../sources/{name}.md) · '
                 'Boards drawn with python-chess and Cburnett pieces by Colin M. L. Burnett. [Credits](../THIRD_PARTY_NOTICES.md)')
    pgn = '\n\n'.join(g.accept(chess.pgn.StringExporter(columns=None)) for g in chapters)+'\n'
    for g, h in zip(chapters, parse(pgn), strict=True):
        assert str(g) == str(h)
    write(ROOT / f'pgn/{name}-repertoire.pgn', pgn, check)
    write(ROOT / f'guides/{name}.md', '\n\n'.join(guide)+'\n', check)
    write(ROOT / f'sources/{name}.md', '\n\n'.join(sources)+'\n', check)
    print(name, len(games), 'games,', len(chapters), 'boards and lessons')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for key in GUIDES:
        build(key, args.check)
