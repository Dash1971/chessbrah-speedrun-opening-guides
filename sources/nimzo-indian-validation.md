# Nimzo-Indian · checks and analysis

[Guide](../guides/nimzo-indian.md) · [Game index](nimzo-indian.md) · [Positions](nimzo-indian-positions.json) · [Engine searches](nimzo-indian-engine.json)

Stockfish 18 searched each position twice, first freely and then restricted to Aman’s move. Each pair used a fresh process at default settings and a 420,000-node limit per search. Scores are in centipawns **from Black’s perspective**. A positive number favours Aman. Independent searches can disagree slightly even on the same move. Use these scores to compare moves in one position.

- **Boards 2–5.** The repeatable setup gives White chances. The engine would play ...e5 earlier. After White commits to d5 it favours Black. Compare the score after White’s different ninth move on board 7.
- **Board 9.** The engine slightly prefers the bishop capture on e4. Aman explains why ...exd4 is easier to calculate than the immediate knight capture.
- **Board 17.** Both retreats are playable. The engine favours ...Na5. Aman uses ...Nb8 to demonstrate a route to c5.
- **Board 23.** The major tactical warning. The game continued with Qxe5+. The alternative Bxe5+ exploits the diagonal to h8. The defensive queen trade was better for Black than ...Qf5.
- **Board 28.** ...c6 challenges the centre immediately. The game illustrates a slower knight route after White allows the position to close.

| Board | Position | Engine | Score | Played | Score |
| --- | --- | --- | ---: | --- | ---: |
| 1 | [Which defender of e4 can you pin?](../guides/nimzo-indian.md#pin) | `Bb4` | -24 | `Bb4` | -21 |
| 2 | [Why put the second knight on d7?](../guides/nimzo-indian.md#develop) | `e5` | +11 | `Nbd7` | -37 |
| 3 | [What changed when White castled?](../guides/nimzo-indian.md#release) | `e5` | -35 | `Bxc3` | -50 |
| 4 | [How can you give the c8-bishop a choice?](../guides/nimzo-indian.md#b6) | `Re8` | -56 | `b6` | -72 |
| 5 | [White has pushed d5. Which pawn stays put?](../guides/nimzo-indian.md#close) | `Nc5` | +115 | `e5` | +103 |
| 6 | [How can one knight move do three jobs?](../guides/nimzo-indian.md#blockade) | `Nc5` | +124 | `Nc5` | +132 |
| 7 | [What if White gets to e4 first?](../guides/nimzo-indian.md#stop) | `e5` | -69 | `e5` | -73 |
| 8 | [Where can the bishop add another attack?](../guides/nimzo-indian.md#long-diagonal) | `Ba6` | -45 | `Bb7` | -51 |
| 9 | [Both e-pawns are under attack. Which capture comes first?](../guides/nimzo-indian.md#order) | `Bxe4` | +144 | `exd4` | +105 |
| 10 | [What is the bishop on b7 doing now?](../guides/nimzo-indian.md#escape) | `Bc8` | +367 | `Bc8` | +380 |
| 11 | [Both knights can take e4. Which one uncovers a second attack?](../guides/nimzo-indian.md#uncover) | `Nxd3` | +260 | `Nfxe4` | +244 |
| 12 | [Which of White’s advantages can you trade away?](../guides/nimzo-indian.md#pair) | `Bf5` | +304 | `Bf3` | +294 |
| 13 | [White just took your knight. Can the recapture wait?](../guides/nimzo-indian.md#fork) | `f3+` | +440 | `f3+` | +451 |
| 14 | [Which open file leads to a passed pawn?](../guides/nimzo-indian.md#invade) | `Rb1` | +608 | `Rb2` | +668 |
| 15 | [What is White pinning?](../guides/nimzo-indian.md#counterpin) | `c5` | +21 | `h6` | +3 |
| 16 | [Do you need to wait for White to castle?](../guides/nimzo-indian.md#check) | `Bxc3+` | +88 | `Bxc3+` | +94 |
| 17 | [Where would you like this knight three moves from now?](../guides/nimzo-indian.md#retreat) | `Na5` | +174 | `Nb8` | +113 |
| 18 | [Can you install the knight with tempo?](../guides/nimzo-indian.md#arrival) | `g6` | +203 | `Nc5` | +154 |
| 19 | [Who is ready for the g-file to open?](../guides/nimzo-indian.md#h-file) | `gxh4` | +357 | `gxh4` | +358 |
| 20 | [Which attacking piece would you gladly exchange?](../guides/nimzo-indian.md#trade) | `h3` | +578 | `Qf4` | +670 |
| 21 | [Does taking the knight guarantee doubled pawns?](../guides/nimzo-indian.md#recapture) | `Bxc3` | -24 | `Bxc3` | -27 |
| 22 | [Which bishop will a pawn push attack?](../guides/nimzo-indian.md#risk) | `Qe8` | -24 | `g5` | -100 |
| 23 | [Which rook is vulnerable if the e5-pawn falls?](../guides/nimzo-indian.md#danger) | `Qxe7` | -124 | `Qf5` | -628 |
| 24 | [How can you keep control of e4 when White plays Qc2?](../guides/nimzo-indian.md#classical) | `d5` | -27 | `d5` | -18 |
| 25 | [White has spent time moving the c-pawn twice. Where can you open lines?](../guides/nimzo-indian.md#break) | `e5` | +74 | `e5` | +76 |
| 26 | [What became possible when the bishop reached c5?](../guides/nimzo-indian.md#fork-queen) | `Nf2+` | +510 | `Nf2+` | +505 |
| 27 | [Same queen on c2. Why try the exchange again?](../guides/nimzo-indian.md#choice) | `Bxc3` | -19 | `Bxc3` | -23 |
| 28 | [The c5 outpost is available. Where else could the knight go?](../guides/nimzo-indian.md#reroute) | `c6` | +16 | `Nf8` | -48 |
| 29 | [Which black piece has the worst view?](../guides/nimzo-indian.md#recycle) | `Bc8` | +108 | `Bc8` | +122 |
| 30 | [What is the connection between the a8-rook and h3?](../guides/nimzo-indian.md#double) | `Rah8` | +347 | `Rah8` | +355 |

Run `python3 scripts/build_nimzo_indian.py --check` with the repository’s Python dependencies to check the source moves, saved engine variations, diagrams, guide lines and exported games. The command uses the saved searches. Add `--pdf` with the print dependencies to verify the sheet.
