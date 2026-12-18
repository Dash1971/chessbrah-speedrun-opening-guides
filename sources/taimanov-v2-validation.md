# Taimanov V2 · validation and tactical notes

[Guide](../guides/taimanov-v2.md) · [Comparison](../guides/taimanov-v2-comparison.md) · [Video matching method](taimanov-v2.md) · [Search records](taimanov-v2-engine.json)

## Recorded play

The 113 chapter matches contain **8,060 plies**. Each game was replayed against the [source scores](taimanov-v2-original-games.pgn). All original tags, results, clock values, moves and final FENs agree. The annotated file adds 313 editorial move notes and one opening link per game. The [12-game update](../pgn/taimanov-v2-episodes-20-21.pgn) contains the five games from Part 20 and seven from Part 21 in the same order as the full file. It adds 38 move notes and 12 opening links. Scores are in playlist order with the original PGN text preserved inside each game and blank lines normalized between games.

Every one of the 26 study main lines is a prefix of its source game. A star marks an excerpt even if it includes the mating move. The 11 analysis branches are editorial variations. All lines parse legally. The [guide](../guides/taimanov-v2.md) has 37 diagrams and the [comparison](../guides/taimanov-v2-comparison.md) has 18. Three appear in both. All 1,514 piece placements in the 52 SVGs were checked against the replayed boards with Black at the bottom. Six diagrams come from the [original model lines](../pgn/taimanov-sicilian-repertoire.pgn), including the long castling variation in chapter 3. The other 46 come from V2 game scores.

For the comparison, positions were matched by piece placement, side to move, castling rights and legal en passant square, ignoring move counters. The 16 games reaching the position after `5.Nc3 Qc7` include transpositions through `2.Nc3`, `3.Nc3` or `1.Nf3`. G103, G117, G118, G134 and G158 reached the position after `6.Be3 a6 7.Be2`. G158 reversed the bishop moves. G141 and G143 featured `6.Nxc6` immediately after `5...Qc7`. In G155 and G164 White took on c6 a move earlier. G079, G121, G126 and G136 were the four direct Smith–Morra offers. These small samples describe the published games and cannot establish a change in opening theory.

## What to calculate before copying the game

| Game | Finding |
| --- | --- |
| [G117](taimanov-v2.md#g117) | Aman’s preference for `7...Nf6` is a repertoire choice. The search also liked `7...b5`. After `7...Nf6 8.O-O` it preferred `8...Be7` to the played `8...Bb4`. |
| [G103](taimanov-v2.md#g103) | `11...h5` illustrates the en passant trick. The stronger immediate pressure in this search was `11...b4 12.Na4 O-O` (−1.08 before Black’s choice, −0.12 after the played move). |
| [G146](taimanov-v2.md#g146) | White could keep the pressure with `10.Bf4` after `9...h5`. The sacrifice `10.Bxb5` gave Black a chance to insert `10...Nxd4`, as in G025. The game went `10...axb5`. Later the sequence `15...Qxd6 16.Qxd6 Ra1+` works because Black regains the queen with the b4-bishop. |
| [G144](taimanov-v2.md#g144) | `9...Bxc6` was also available. The game illustrates the battery after `9...Qxc6`. The mate only became immediate when `16.Ng3` blocked the white queen’s defence of g2. |
| [G098](taimanov-v2.md#g098) | The search gave about +0.20 both before and after `5...Bc5`. White had `6.Nb3`. After `6.Be3 Qb6` the position already favoured Black, and `7.Nxc6` allowed the in-between capture on e3. |
| [G104](taimanov-v2.md#g104) | After `10...Ng4`, `11.Ne2` leaves the f3-knight guarding h2. The recorded `11.Ne1` allows mate in one. |
| [G115](taimanov-v2.md#g115) | `8...Nxe4` does not force a pawn win. The search found `9.d5 Qa5+` near level. Only after `9.Qxe4` does the fork on d5 hit both queen and bishop. |
| [G112](taimanov-v2.md#g112) | `7...d6` is a useful retreat-square example. The engine preferred the immediate check `7...Qh4+ 8.g3`, taking advantage of White’s early f-pawn move. |
| [G148](taimanov-v2.md#g148) and [G160](taimanov-v2.md#g160) | These games reached the same Bind position before Black’s fifth move. The search preferred `5...Nf6` in both. In G160 Aman tried `5...Bc5` and White chose `6.Nb5`. The engine preferred `6.Nb3`. |
| <a id="g150-review"></a>[G150](taimanov-v2.md#g150) | The Wing Gambit shows a legal en passant capture. The search preferred `4...e6` to the played `4...bxc3` and `5.Nxc3` to White’s `5.dxc3`. |
| [G158](taimanov-v2.md#g158) | The search agreed with `8...Ne5` and White’s `9.Qd2`. The knight later attacked the queen again from c4. |
| <a id="g164-review"></a>[G164](taimanov-v2.md#g164) | After `10.Nd2` the engine preferred `10...Nd7`. Aman played `10...a5`. White could have pushed e5 straight away instead of playing b3. |

## Additional checks on the annotations

- In [G084](taimanov-v2.md#g084), `12...Ne5` attacks the queen on d3 and knight on f3. In the alternative `13.Nxe5 dxe5`, the **pawn** then attacks the bishop on f4. In the game White played `13.Nd4` and lost the queen.
- In [G107](taimanov-v2.md#g107), the queen on c6 blocks the b7-bishop. After `12...Nxe4`, the hypothetical `13.Bxe4 Qxe4` threatens mate on g2. White actually played `13.Nd4`.
- In [G068](taimanov-v2.md#g068), the a-file matters while the queen is still on a4. The alternative `6.Nf3 b5 7.Bxb5 axb5 8.Qxa8` illustrates the risk. In the game the queen went to c4 first.

## Scope and reproduction

Stockfish 18 ran with one thread per search, 96 MiB hash cleared before each search, full game history, single PV and no external tablebases. In Parts 1–19, a 40,000-node screen covered 2,212 positions after plies 6 through 28 where a next move existed. The [retained review](taimanov-v2-engine.json) covers 99 searches at a 1,200,000-node limit, including both sides of each of the 26 study decisions and selected tactical continuations. Positive centipawns favour White. A score beginning with # denotes mate. Scores before and after a move are independent searches, so small differences can reflect search variation. This is a focused review of the opening material. It does not assess every move of every game.

From the repository root run the following commands. The check works offline. It checks timestamps against chapter bounds, replays the PGNs and the three examples above, verifies the stored engine lines against their source positions and compares the generated files byte for byte. Omit `--check` to rebuild the annotated PGNs and SVGs from the archived scores and manifests.

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/build_taimanov_v2.py --check
```

To repeat an engine search, find its ArchiveID by prefixing the zero-padded game number with G. Start at the initial position, replay the indicated number of plies in that score and compare with the saved FEN. Clear the hash and use `go nodes 1200000` with the settings above. Exact engine scores can vary with the build.

The SHA-256 of the source PGN is `a192c25087b2efdd1d6bfe3ba9bbc7b436ebc4681132ac4bb86b9107f2590375`.
