# Ruy López · checks and analysis

[Illustrated guide](../guides/ruy-lopez.md) · [Game index](ruy-lopez.md) · [Position data](ruy-lopez-positions.json) · [Game notes](ruy-lopez-games.json) · [Engine output](ruy-lopez-engine.json)

## What the engine changes

The guide follows the moves that were played. **Analysis** in the repertoire PGN identifies an added variation. Stockfish 18 searched each diagram twice, once freely and once restricted to the recorded first move. Each search used 420,000 nodes at default settings. A fresh process handled each pair of searches. Small differences between the scores are normal. Scores are in centipawns from White’s perspective, with positive values favouring White.

- **Board 6.** The move in green is the opponent’s mistake against Aman. The engine prefers castling in the Exchange Variation. The point of including the error is to show why a rook on e1 changes the calculation on board 7.
- **Boards 13 and 16.** In both positions Stockfish likes g4. In the first, Aman broke the pin without moving another pawn. In the second, Nf4 let Black put up more resistance. A rook on e6 can help defend d6 until Black moves it away.
- **Board 18.** The search with Kf6 returned an equal score. Opposite-coloured bishops give the defender drawing chances. The game demonstrates how Aman made the defence difficult.
- **Board 23.** The pretty mate depended on ...h5. After ...Rfd8, White has a large advantage but cannot count on that finish.
- **Board 27.** Raxd1 was a good alternative to the discovered check. White’s advantage here did not translate into a win.
- **Board 28.** The rook sacrifice was playable. Stockfish prefers Bg5, developing the last bishop and pinning the knight on f6 to the queen.

| Board | Position | Engine choice | Score | Played | Score |
| --- | --- | --- | ---: | --- | ---: |
| 1 | [Why leave c3 free?](../guides/ruy-lopez.md#spanish) | `Bb5` | +39 | `Bb5` | +35 |
| 2 | [What do you want on d4 after the exchange?](../guides/ruy-lopez.md#c-pawn) | `d4` | +56 | `c3` | +55 |
| 3 | [Which piece can defend e4 and clear f1?](../guides/ruy-lopez.md#rook) | `Re1` | +61 | `Re1` | +55 |
| 4 | [Which recapture clears a square for the knight?](../guides/ruy-lopez.md#recapture) | `cxd4` | +63 | `cxd4` | +70 |
| 5 | [Can you keep the pressure on c6?](../guides/ruy-lopez.md#retreat) | `Ba4` | +39 | `Ba4` | +37 |
| 6 | [Is e5 really a free pawn?](../guides/ruy-lopez.md#exchange) | `O-O` | 0 | `Nxe5` | -68 |
| 7 | [Why does Black chase the bishop now?](../guides/ruy-lopez.md#chase) | `Re1` | +38 | `Re1` | +43 |
| 8 | [Can you gain time while building the centre?](../guides/ruy-lopez.md#tempo) | `d4` | +39 | `d4` | +38 |
| 9 | [Which two pieces share a weakness?](../guides/ruy-lopez.md#fork) | `d5` | +399 | `d5` | +393 |
| 10 | [Can the bishop retreat to c2?](../guides/ruy-lopez.md#no-room) | `d4` | +71 | `d4` | +73 |
| 11 | [What changed since the last diagram?](../guides/ruy-lopez.md#hide) | `Bc2` | +227 | `Bc2` | +234 |
| 12 | [How can you keep Black’s knight out of d4?](../guides/ruy-lopez.md#pin) | `c3` | +63 | `c3` | +56 |
| 13 | [Can you chase the bishop without playing g4?](../guides/ruy-lopez.md#reroute) | `g4` | +64 | `Nf1` | +43 |
| 14 | [What would it cost to save the bishop?](../guides/ruy-lopez.md#counter) | `dxe5` | +217 | `dxe5` | +210 |
| 15 | [Which pawn will ...c5 leave behind?](../guides/ruy-lopez.md#target) | `g4` | +98 | `Nd5` | +39 |
| 16 | [How can the knight move with a threat?](../guides/ruy-lopez.md#win-pawn) | `g4` | +220 | `Nf4` | +52 |
| 17 | [Where should the second rook go?](../guides/ruy-lopez.md#file) | `Rd6` | +195 | `Red1` | +108 |
| 18 | [Which side should your king head for?](../guides/ruy-lopez.md#king) | `Kf6` | +27 | `Kf6` | 0 |
| 19 | [How can you chase the knight and develop a bishop?](../guides/ruy-lopez.md#bishops) | `e5` | +255 | `b3` | +269 |
| 20 | [Which pawn should move first?](../guides/ruy-lopez.md#first) | `d5` | +263 | `d5` | +267 |
| 21 | [How do you bring the other bishop into play?](../guides/ruy-lopez.md#second) | `e5` | +290 | `e5` | +376 |
| 22 | [Would you welcome a queen trade?](../guides/ruy-lopez.md#queens) | `Qd3` | +321 | `Qd3` | +352 |
| 23 | [How do you bring the bishop on b2 into the attack?](../guides/ruy-lopez.md#mate) | `Ng4` | +500 | `Ng4` | +501 |
| 24 | [Would you still insist on c3?](../guides/ruy-lopez.md#exception) | `Nc3` | +91 | `Nc3` | +88 |
| 25 | [How do you develop with tempo?](../guides/ruy-lopez.md#develop) | `Bd5` | +165 | `Bg5` | +93 |
| 26 | [Can you pull the king into the open?](../guides/ruy-lopez.md#check) | `Bxf7+` | +675 | `Bxf7+` | +672 |
| 27 | [Your queen has gone. Do you take theirs straight back?](../guides/ruy-lopez.md#discovery) | `Raxd1` | +487 | `Nc4+` | +455 |
| 28 | [Can you see past the rook sacrifice?](../guides/ruy-lopez.md#sacrifice) | `Bg5` | +270 | `Rxe4` | +114 |
| 29 | [Can you save the bishop and keep both threats?](../guides/ruy-lopez.md#both) | `Bc2` | +130 | `Bc2` | +131 |
| 30 | [How do you stop Black castling on either side?](../guides/ruy-lopez.md#castle) | `Bg7` | +465 | `Bg7` | +468 |

## Build and verify

Run these commands from the repository root with Python 3.10 or later.

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/build_ruy_lopez.py
python3 scripts/build_ruy_lopez.py --check
```

The script selects the games from the V1 archive, checks the moves, clocks, diagram positions, first arrows and variations, and rebuilds the board SVGs and two annotated PGNs. It checks the 34 interactive chapters separately against the same scores, including all 139 decisions for White. Check mode compares generated files byte for byte, tests the numbered lines in the guide against the move trees, and checks the game and teaching links. The offline check reads the saved engine data. It does not run a fresh engine search or contact YouTube.
