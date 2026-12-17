# King’s Indian Defense · checks and analysis

[Guide](../guides/kings-indian-defense.md) · [Source index](kings-indian-defense.md) · [Positions and annotations](kings-indian-defense-positions.json) · [Stockfish output](kings-indian-defense-engine.json)

## What to take from the engine checks

The main lines are Aman’s recorded moves. The variations marked **Analysis** are editorial. Stockfish 18 checked every diagram twice with a budget of 420,000 nodes per search, once unrestricted and once with the played move required at the root. Each diagram used a new engine process, default settings and the same process for the two searches. The scores below are from White’s perspective in centipawns. A positive number favours White. A mate score is in moves. The two searches can disagree even if they choose the same move.

- **Diagram 4.** Both `10...Qe7` and Aman’s `10...Qe8` get out of the pin. The engine preferred e7. The guide explains how Aman used e8.
- **Diagram 8.** The extra pawn is real. White could play `14.Nxe5 Bxe5 15.Qd2` instead of castling immediately. The later pin on d4 depended on White’s subsequent play.
- **Diagram 13.** After `27...Qxg3+ 28.Kh1`, `28...Qg2#` mates a move faster than the finish Aman chose. Both lines are in the repertoire.
- **Diagram 18.** After `14...Qh4` the threat on h2 is a check. The f-pawn has gone, so f2 is available to the king. The loose bishop on c4 is the other target.
- **Diagram 27.** The fork restores material. The bishop retreat in game 46 is a useful alternative to the exchange in game 36.
- **Diagram 29.** Stockfish preferred `8...Ne7`. The game illustrates a longer route via b8 that Aman explicitly discusses in Part 12.

| Diagram | Position | Free search | Score | Played | Score |
| --- | --- | --- | ---: | --- | ---: |
| 1 | [The knight belongs on d7 in this setup](../guides/kings-indian-defense.md#start) | `6...e5` | +58 | `Nbd7` | +71 |
| 2 | [Can the bishop on g2 see e4?](../guides/kings-indian-defense.md#loose-e4) | `7...Nxe4` | -65 | `Nxe4` | -63 |
| 3 | [Why the knight goes to d7](../guides/kings-indian-defense.md#break) | `7...e5` | +79 | `e5` | +74 |
| 4 | [Get out of the pin](../guides/kings-indian-defense.md#open-file) | `10...Qe7` | +37 | `Qe8` | +99 |
| 5 | [Which bishop do you want to trade?](../guides/kings-indian-defense.md#exchange) | `12...Nf4` | +66 | `Nf4` | +69 |
| 6 | [A rook on the second rank](../guides/kings-indian-defense.md#invasion) | `19...Rb2` | -347 | `Rb2` | -356 |
| 7 | [Who protects h6?](../guides/kings-indian-defense.md#shelter) | `10...Kh7` | +81 | `Kh7` | +86 |
| 8 | [A pawn for the dark squares](../guides/kings-indian-defense.md#pawn-offer) | `13...Ne5` | +38 | `Ne5` | +36 |
| 9 | [A diagonal from d4 to g1](../guides/kings-indian-defense.md#pin) | `27...Bd4` | -724 | `Bd4` | -731 |
| 10 | [The bishop stays on h4](../guides/kings-indian-defense.md#closed) | `12...f5` | -42 | `f5` | -33 |
| 11 | [Clear f6 by trading knights](../guides/kings-indian-defense.md#clear-f6) | `11...Nc5` | +30 | `cxd5` | +25 |
| 12 | [How to strand a bishop on g3](../guides/kings-indian-defense.md#bishop-trap) | `16...Nc5` | -242 | `g5` | -207 |
| 13 | [The bishop comes out on move 24](../guides/kings-indian-defense.md#last-bishop) | `24...Bh3` | -1098 | `Bh3` | #-9 |
| 14 | [Undermine the pawn on b4](../guides/kings-indian-defense.md#a-file) | `8...a5` | -94 | `a5` | -81 |
| 15 | [The price of giving up c5](../guides/kings-indian-defense.md#fork) | `13...Nd3+` | -614 | `Nd3+` | -610 |
| 16 | [Challenge the base of the centre](../guides/kings-indian-defense.md#four-pawns) | `6...c5` | +25 | `c5` | +33 |
| 17 | [How many pieces can attack e5?](../guides/kings-indian-defense.md#overreach) | `11...Ng4` | +24 | `Ng4` | +36 |
| 18 | [One queen move and two threats](../guides/kings-indian-defense.md#double-attack) | `14...Qh4` | -415 | `Qh4` | -446 |
| 19 | [Same f-pawn, different centre](../guides/kings-indian-defense.md#stonewall) | `10...Ngxe5` | -106 | `Ngxe5` | -109 |
| 20 | [Which piece can defend d4?](../guides/kings-indian-defense.md#jobava) | `14...Bxf3` | -72 | `Bxf3` | -73 |
| 21 | [What do you get for doubled pawns?](../guides/kings-indian-defense.md#doubled) | `8...Bxf6` | -114 | `exf6` | -114 |
| 22 | [Bring the second rook](../guides/kings-indian-defense.md#patience) | `17...Rae8` | -321 | `Rae8` | -334 |
| 23 | [When a queen trade helps](../guides/kings-indian-defense.md#queens) | `9...Qxd1+` | -188 | `Qxd1+` | -189 |
| 24 | [A race on opposite wings](../guides/kings-indian-defense.md#english) | `11...a5` | +74 | `f5` | +89 |
| 25 | [White took one pawn too many](../guides/kings-indian-defense.md#transposition) | `9...Nh5` | -339 | `Nh5` | -346 |
| 26 | [Pin the defender of d4](../guides/kings-indian-defense.md#modern) | `8...Bg4` | -73 | `Bg4` | -79 |
| 27 | [One pawn attacks two pieces](../guides/kings-indian-defense.md#pirc) | `7...d5` | +20 | `d5` | +29 |
| 28 | [The check on f7 changes the combination](../guides/kings-indian-defense.md#check) | `7...Rxf7` | -2 | `Rxf7` | -6 |
| 29 | [A route back into the game](../guides/kings-indian-defense.md#retreat) | `8...Ne7` | +39 | `Nb8` | +110 |

## Rebuild and verify

Run from the repository root with Python 3.10 or later.

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/build_kings_indian_defense.py
python3 scripts/build_kings_indian_defense.py --check
```

The build reads the original PGNs and saved manifests. It replays each chapter, checks the diagram FEN and first arrow, checks the recorded continuation against the game, parses the analysis branches and verifies the clock values. It writes the full annotated scores, the repertoire excerpts and the SVGs. The interactive study is a separate input. The checker compares each lesson’s starting position and main line with the corresponding full score, and verifies the six final tests are free of arrows. Check mode compares the generated files byte for byte, checks the video references and matches numbered lines in the guide to the games or annotated variations at the correct move number.

The offline check uses the saved engine results. It does not rerun Stockfish or download video previews. The one-page PDF uses the same diagrams as the guide.
