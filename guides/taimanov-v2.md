# The Taimanov, as Aman Hambleton Plays It — V2

A practical guide to Aman's second Taimanov speedrun, from the 400–500 episode through the 2400–2500 finale. Start with the usual squares for Black's pieces, then look at the moves White can play to change the order.

[Source series](https://www.youtube.com/playlist?list=PLNfP7MHfyP-0) · [Annotated repertoire PGN](../pgn/taimanov-v2-repertoire.pgn) · [113 complete games](../pgn/taimanov-v2-games.pgn) · [Parts 20–21 only](../pgn/taimanov-v2-episodes-20-21.pgn) · [Video index](../sources/taimanov-v2.md)

**New in Parts 20 and 21.** In the study PGN, try [the knight first against the Bind](#bind-knight) in chapter 24, [chase the queen on d3](#queen-d3) in chapter 25 and [bring a rook to a2](#a-file) in chapter 26.

If you know the [first Taimanov guide](taimanov-sicilian.md), start with [what changed in V2](taimanov-v2-comparison.md). The [one-page cheat sheet](taimanov-v2-cheat-sheet.pdf) is a quick reminder for later.

All boards are shown from Black's side, matching Aman's point of view in the speedrun. Green arrows show Black's plans, blue arrows show piece routes or lines, red marks an immediate tactical target, and gold circles mark the square that makes the idea work.

### Guide map

- **Build the system** — [core setup](#1-the-core-system), [the knight on b5](#when-the-knight-jumps-to-b5), [d4 exchanges](#2-when-to-exchange-on-d4) and [c6 recaptures](#3-the-c6-recapture-decision).
- **Play the main structures** — [short castling](#4-white-castles-short-build-on-the-queenside), [English Attack](#5-the-english-attack), [quiet development](#6-quiet-be2-and-bd3-setups) and [the bxc6 structure](#7-the-bxc6-structure).
- **Handle deviations** — [Maróczy](#8-the-maroczy-bind-with-5c4), [Bowdler](#9-the-bowdler-attack-with-3bc4), [Alapin](#10-the-alapin-with-2c3), [Smith-Morra, Bb5 and f4](#11-smith-morra-bb5-and-f4-systems) and [Nb3](#12-the-knight-on-b3).
- **Convert the position** — [tactical themes](#13-recurring-tactical-themes), [endgames](#14-structures-and-endgames), [practical play](#15-practical-play) and the [final checklist](#16-practical-checklist).

## 1. The core system

`1.e4 c5 2.Nf3 e6 3.d4 cxd4 4.Nxd4 Nc6 5.Nc3 Qc7`

Aman explains why he starts with the queen on c7 in [the first run](https://www.youtube.com/watch?v=dGIh4Ex-NCg&t=125s) and [again in V2](https://www.youtube.com/watch?v=DU-1JCpGgjk&t=156s). Start by looking at the two white knights. The one on d4 can exchange on c6. The one on c3 defends the pawn on e4. Much of the Taimanov is about what happens when one of those knights moves.

<a id="starting-position"></a>

<div>
  <img src="assets/taimanov-v2/starting-position.svg" alt="The Taimanov after 5...Qc7, viewed from Black's side" width="480"/>
  <p><strong>The starting position after 5...Qc7.</strong> The queen backs up the knight on c6 and looks along the diagonal towards h2. Black usually plays <code>...a6</code> next to keep a knight out of b5. The pawn on d7 can still go one square or two.</p>
</div>

Black's usual destinations are easy to remember in pairs.

- **`...a6` and `...b5`** give the light-squared bishop a home on b7. A further `...b4` can drive away the defender of e4.
- **`...Bb7` and `...Rc8`** put two pieces behind the knight on c6. When the knight moves, check what both pieces can see.
- **`...Nf6` and `...Be7`** prepare castling. If White plays `Be3` and `Be2` together, look at [the other square for the bishop](#bishop) before settling on e7.

Only 16 of the 113 games reached the diagram, counting transpositions. If White puts a pawn on [c3](#alapin) or [c4](#bind), or a bishop on [c4](#bowdler), the position has already changed.

### When the knight jumps to b5

Look at the queen. If she is on d8, Black has time to keep the knight out of d6. If she has reached c7, White has attacked her as well.

In [the game against terribleatchesss](https://www.youtube.com/watch?v=TYnLgh2OmXc&t=1352s), White jumped before Black had played `...Qc7`.

`4...Nc6 5.Nb5 d6 6.c4 Nf6 7.N1c3 a6 8.Na3`

<a id="early-knight"></a>

<div>
  <img src="assets/taimanov-v2/early-knight.svg" alt="The knight arrived before the queen moved, viewed from Black's side" width="480"/>
  <p><strong>After 8.Na3.</strong> Black has taken d6 away from the knight. White's pawn on c4 controls b5, so Aman played <code>8...b6 9.Be2 Bb7</code>. One square is enough to let the bishop out.</p>
</div>

<a id="late-knight"></a>

<div>
  <img src="assets/taimanov-v2/late-knight.svg" alt="The knight arrived with tempo, viewed from Black's side" width="480"/>
  <p><strong>After 5.Nc3 Qc7 6.Ndb5.</strong> The knight attacks c7 and eyes d6. The queen can solve both problems with <code>6...Qb8</code>. Follow the blue line back to d6.</p>
</div>

Against [Edylorram](https://www.youtube.com/watch?v=_oWSz_yD7H8&t=1080s), the game went `6...Qb8 7.g3 a6 8.Nd4 Qc7`. Put a finger on the queen and another on the knight. Both pieces are back where they started. White has gained `g3` and Black has gained `...a6`.

## 2. When to exchange on d4

After the initial pawn exchange on d4, there is a second decision. Should the c6-knight take the white knight on d4? Work out which piece will recapture and how to attack it.

The same game continued `9.Bg2 Nf6 10.O-O Nxd4 11.Qxd4 Bc5 12.Qd1`. Black developed the bishop with an attack on the queen. That is a good reason to exchange.

Sometimes the queen comes to d4 of her own accord. In [the game against RML4589](https://www.youtube.com/watch?v=Nk7PqmANDw8&t=1336s), White played `2.Nc3 e6 3.d4 cxd4 4.Qxd4 Nc6 5.Qa4 a6 6.Qc4`.

<a id="queen"></a>

<div>
  <img src="assets/taimanov-v2/queen.svg" alt="The square the queen just left, viewed from Black's side" width="480"/>
  <p><strong>After 6.Qc4.</strong> The queen has just left the a-file. Black can now gain time with <code>6...b5 7.Qe2 Bb7 8.Nf3 Rc8</code>. The gold circle shows why the timing matters.</p>
</div>

Leave the queen on a4 for a moment. After `6.Nf3 b5? 7.Bxb5 axb5 8.Qxa8`, the rook falls. Once the a6-pawn captures on b5 the a-file is clear.

## 3. The c6 recapture decision

After `Nxc6`, look at b7 before deciding how to take back. In [Part 19](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=635s) Aman reached both of the following positions within a few games.

<a id="center"></a>

<div>
  <img src="assets/taimanov-v2/center.svg" alt="The queen can take, but should it?, viewed from Black's side" width="480"/>
  <p><strong>After 5.Nc3 Qc7 6.Nxc6.</strong> The b-pawn is still at home. With <code>6...bxc6</code> Black gets a pawn that supports <code>...d5</code>. The original c-pawn was exchanged on d4, so there are no doubled pawns.</p>
</div>

<a id="battery"></a>

<div>
  <img src="assets/taimanov-v2/battery.svg" alt="The bishop is already on b7, viewed from Black's side" width="480"/>
  <p><strong>After 6.Be3 a6 7.Bd3 b5 8.O-O Bb7 9.Nxc6.</strong> The b-pawn is on b5. The bishop on b7 can take, but <code>9...Qxc6</code> puts the queen in front of it. Follow the diagonal from b7 through e4 to g2.</p>
</div>

In [the second game](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=1525s), the bishop on d3 and knight on c3 both guarded e4. Aman brought another attacker with `10.Qg4 Nf6` and removed a defender with `11.Qg3 b4 12.Ne2`. Now `12...Nxe4 13.Bxe4 Qxe4` brought the queen two squares closer to the king. [See how the diagonal decided the game](#battery-finish).

## 4. White castles short. Build on the queenside

`5.Nc3 Qc7 6.Be2 a6 7.O-O`

White has castled with the c1-bishop still at home. [Against Nooryak](https://www.youtube.com/watch?v=R2ZNByopD7I&t=923s), Aman had time for the full queenside setup. He [explains why this works so often in blitz](https://www.youtube.com/watch?v=R2ZNByopD7I&t=1289s).

<a id="short"></a>

<div>
  <img src="assets/taimanov-v2/short.svg" alt="The quiet route after Be2, viewed from Black's side" width="480"/>
  <p><strong>After 7.O-O.</strong> Start with <code>7...b5</code>. If the pawn can advance again it will attack the c3-knight. White played <code>8.a3</code> to prevent that, giving Black time for <code>8...Bb7 9.Be3 Rc8</code>.</p>
</div>

At first the rook looks rather buried on c8. The queen is in front of it and the knight is in front of the queen. Watch what changes after `10.Qd2 Nf6 11.Rad1 Be7 12.Bf3`.

<a id="rook"></a>

<div>
  <img src="assets/taimanov-v2/rook.svg" alt="The knight move that opens two lines, viewed from Black's side" width="480"/>
  <p><strong>After 12.Bf3.</strong> The move <code>12...Ne5</code> attacks the bishop on f3. It also clears c6, so the queen looks down the c-file at c3 and the bishop on b7 attacks e4. One knight move has given three black pieces something to do.</p>
</div>

White answered the threat to the bishop with another threat, `13.Bf4`. Black castled and then played `...d6`. The d-pawn now had a job. It supported the knight on e5.

## 5. The English Attack

White wants `Be3`, `Qd2`, `f3` and long castling. The f-pawn supports e4 and the advance `g4`. The order matters because before `f3` Black can sometimes play `...Ng4` to attack the bishop.

In [the last game of Part 19](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=2106s), Aman considers what happens if that bishop goes to f4. From there it attacks the queen on c7. He chose `7.Qd2 Nf6 8.O-O-O b5`.

<a id="race"></a>

<div>
  <img src="assets/taimanov-v2/race.svg" alt="The a-file after long castling, viewed from Black's side" width="480"/>
  <p><strong>After 9.f3.</strong> White is ready for <code>g4</code>. Black played <code>9...h5</code> to control that square. On the other wing the b5-pawn looks loose, but taking it can open the a-file beside the white king.</p>
</div>

### Before and after g4

<a id="brake"></a>

<div>
  <img src="assets/taimanov-v2/brake.svg" alt="Stop the pawn before it moves, viewed from Black's side" width="480"/>
  <p><strong>Before g4, after 11.Rhg1.</strong> The rook has arrived but the pawn is still on g2. After <code>11...h5 12.Bf4 Ne5 13.h3 h4</code>, White tried <code>14.g4</code>. The h4-pawn took en passant with <code>14...hxg3</code>. Black gets that chance for one move only.</p>
</div>

Watch [the en passant example](https://www.youtube.com/watch?v=kANOsU8pcwI&t=798s). In [the review](https://www.youtube.com/watch?v=kANOsU8pcwI&t=1044s) the other wing matters too. Check `11...b4` against the c3-knight before spending a move on defence. It was stronger in the [analysis of this game](../sources/taimanov-v2-validation.md).

<a id="hook"></a>

<div>
  <img src="assets/taimanov-v2/hook.svg" alt="When g4 is already on the board, viewed from Black's side" width="480"/>
  <p><strong>After g4, with White's last move 13.h5.</strong> White has occupied h5, but <code>13...h6</code> prepares to meet <code>14.g5</code> with <code>14...hxg5</code>. Count who can take on h5 once the h-file opens.</p>
</div>

[Aman played](https://www.youtube.com/watch?v=_qa3jahCbOk&t=1964s) `15.Bxg5 Rxh5 16.Rxh5 Nxh5`. The knight from f6 recaptures on h5. The other knight is still on e5, ready for `17.O-O-O Nc4` against the queen on d2.

### The open a-file

Return to [the first board of the English Attack](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=2163s). White went for the b-pawn with `10.Bxb5 axb5 11.Ndxb5 Qb8`. It is also worth checking [the exchange on d4](#sacrifice) before taking on b5.

`12.Bf4 e5 13.Bg5 Bb4 14.Bxf6 Rxa2 15.Nd6+ Qxd6 16.Qxd6`

<a id="rook-check"></a>

<div>
  <img src="assets/taimanov-v2/rook-check.svg" alt="Check on a1 before taking the queen, viewed from Black's side" width="480"/>
  <p><strong>After 16.Qxd6.</strong> Black has just given up the queen. The rook checks from a1 first. After <code>16...Ra1+ 17.Nb1</code>, the bishop on b4 takes the white queen with <code>17...Bxd6</code>. Trace the rook all the way back to the exchange on b5 that cleared the a-file.</p>
</div>

## 6. Quiet Be2 and Bd3 setups

### Be3 before Be2

Compare the [short castling position](#short) with `5.Nc3 Qc7 6.Be3 a6 7.Be2`. The extra bishop move gives Black time to put pressure on e4 before White castles. In all five V2 games that reached this position, Aman played `7...Nf6`.

<a id="bishop"></a>

<div>
  <img src="assets/taimanov-v2/bishop.svg" alt="Be3 before Be2 changes the order, viewed from Black's side" width="480"/>
  <p><strong>After 7...Nf6 8.O-O.</strong> Black plays <code>8...Bb4</code>. The f6-knight attacks e4 and the bishop attacks its defender. White has already castled, so the knight on c3 is free to move. The important question is what it leaves behind.</p>
</div>

- [Against aliaspeluca](https://www.youtube.com/watch?v=6dRhxym3YRo&t=498s), `9.Nb1` allowed `9...Nxe4` immediately.
- [Against Adhru](https://www.youtube.com/watch?v=_qa3jahCbOk&t=1307s), `9.Nxc6 bxc6 10.Qd4 c5` gained time on the queen and cleared the diagonal for `11.Qd3 Bb7`.
- After `8.f3`, the pawn takes over part of the knight's job. In [one game](https://www.youtube.com/watch?v=kANOsU8pcwI&t=798s) Aman played `8...Be7 9.Qd2 b5` and in [the other](https://www.youtube.com/watch?v=_qa3jahCbOk&t=1808s) he played `8...b5` straight away.

Listen to [Aman comparing his blitz choice with his serious game preference](https://www.youtube.com/watch?v=_qa3jahCbOk&t=1690s). The [two boards in the comparison](taimanov-v2-comparison.md#1-be3-and-be2) show the difference after exactly the same White moves.

### Reversing the bishop moves and playing Qd3

[Against Bobby_tricky](https://www.youtube.com/watch?v=RHQtDupeDqM&t=1283s), White began with `1.Nf3` and played Be2 before Be3. After `7...Nf6` the position was exactly the same as in the previous examples. Then White played `8.Qd3`.

<a id="queen-d3"></a>

<div>
  <img src="assets/taimanov-v2/queen-d3.svg" alt="After 8.Qd3 the c6-knight can chase the queen via e5 and c4, viewed from Black’s side" width="480"/>
  <p><strong>After 8.Qd3.</strong> The queen protects e4, but the knight on c6 can attack her twice. Start with <code>8...Ne5</code>. If she retreats to d2, which square lets you attack both the queen and the bishop on e3?</p>
</div>

[Aman spots the second attack](https://www.youtube.com/watch?v=RHQtDupeDqM&t=1316s) as soon as the queen retreats. He prepares it with `9.Qd2 b5 10.O-O Bb7`. Now [11.Rad1 Nc4](https://www.youtube.com/watch?v=RHQtDupeDqM&t=1360s) forks the queen and the bishop on e3. The b5-pawn guards c4. White gives up the other bishop with `12.Bxc4 Qxc4`.

### A bishop on d3

A bishop on d3 protects e4 but gives the c6-knight a target. In [the game against ilankuni](https://www.youtube.com/watch?v=_qa3jahCbOk&t=2400s), the white knight went back to b3 early.

`5.Nb3 Nf6 6.Bd3 Qc7 7.O-O a6 8.Nc3 b5 9.h3 Bb7 10.Be3 Ne5`

<a id="pivot"></a>

<div>
  <img src="assets/taimanov-v2/pivot.svg" alt="The e5-knight attacks d3 and eyes c4, viewed from Black's side" width="480"/>
  <p><strong>After 10...Ne5.</strong> The knight attacks d3 and has a second jump to c4. Look at the b5-pawn. It protects c4, so the knight can go there even if White is ready to exchange. [Follow the knight to c4](#12-the-knight-on-b3).</p>
</div>

## 7. The bxc6 structure

Start from `5.Nc3 Qc7 6.Nxc6 bxc6 7.Bd3 d5 8.O-O Nf6`. White can exchange on d5 or keep the centre closed. These two games in Part 19 are worth watching together.

<a id="exchange"></a>

<div>
  <img src="assets/taimanov-v2/exchange.svg" alt="The b-pawn can recapture on d5, viewed from Black's side" width="480"/>
  <p><strong>Against kingTT3 after 9.exd5.</strong> Follow the pawn that started on b7. It takes on c6, then takes again with <code>9...cxd5</code>. The e6-pawn protects it. The bishop on c8 can develop through d7 and the rook can use the half-open b-file.</p>
</div>

In [this game](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=635s), Black played `12...Rb8` and eventually exchanged rooks on b1. The pawn that started it all was still there in [the ending](#ending).

<a id="advance"></a>

<div>
  <img src="assets/taimanov-v2/advance.svg" alt="The same center with e5 locked in, viewed from Black's side" width="480"/>
  <p><strong>Against babykisser after 9.Qe2 Be7 10.e5 Nd7 11.Bf4.</strong> The c6-pawn has stayed put. With the centre closed, Black can gain time against the bishop with <code>11...g5</code> or look for play on the b-file. The gold circle marks the rook's entry square.</p>
</div>

[Aman tried both ideas](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=1097s) with `11...g5 12.Bg3 h5 13.h3 Rb8 14.Rab1 Rb4`. Before copying the pawn advances, decide where the king will live. Both wings are open to attack. Aman lost this game on time.

### What if White takes on move five?

In the [first game of Part 21](https://www.youtube.com/watch?v=RHQtDupeDqM&t=21s) and [the last](https://www.youtube.com/watch?v=RHQtDupeDqM&t=2428s), White played `5.Nxc6` before the queen had reached c7. Aman took with the b-pawn both times. In the last game, play continued `5...bxc6 6.Bd3 d5 7.O-O Nf6 8.Qe2 Be7 9.c4 O-O 10.Nd2`.

<a id="a-file"></a>

<div>
  <img src="assets/taimanov-v2/a-file.svg" alt="After 10.Nd2 Black can advance the a-pawn while the c6-pawn supports d5, viewed from Black’s side" width="480"/>
  <p><strong>After 10.Nd2.</strong> White’s c4-pawn attacks d5. The pawn on c6 can replace the d-pawn if White takes it. That gives Black time to look for a way into White’s position on the queenside.</p>
</div>

[Follow the a-pawn](https://www.youtube.com/watch?v=RHQtDupeDqM&t=2482s) through `10...a5 11.b3 a4 12.Bb2 Bb7 13.Rab1 axb3 14.axb3 Ra2`. [The rook reaches a2](https://www.youtube.com/watch?v=RHQtDupeDqM&t=2560s) and attacks the bishop on b2. When White finally takes on d5, `15.cxd5 cxd5` replaces Black’s d-pawn with the pawn that started on b7.

**Could White have interrupted that plan?** Yes. After `10...a5`, [the engine prefers](../sources/taimanov-v2-validation.md#g164-review) `11.e5` to the game’s `11.b3`. The pawn attacks the knight on f6, so Black needs to deal with that before pushing the a-pawn again.

## 8. The Maroczy Bind with 5.c4

White's pawns on c4 and e4 control d5. The c4-pawn also makes `...b5` harder to arrange. Black can still attack the centre with pieces.

In [the first example](https://www.youtube.com/watch?v=jX2RYCusphU&t=1099s), White played c4 before d4. The game reached the usual Bind by `3.c4 Nc6 4.Nc3 Nf6 5.d4 cxd4 6.Nxd4 Bc5`.

<a id="bind"></a>

<div>
  <img src="assets/taimanov-v2/bind.svg" alt="A d-pawn recapture in the Bind, viewed from Black's side" width="480"/>
  <p><strong>After 7.Nxc6.</strong> This time the queen is still on d8. With <code>7...dxc6</code> Black opens the d-file and offers a queen exchange. After <code>8.Qxd8+ Kxd8 9.Bg5 e5</code>, the king can step away from d8 later. The bishop on c5 still points at f2.</p>
</div>

### Playing the bishop out first

Against [Brunotheoc](https://www.youtube.com/watch?v=7-KMxSoZmCQ&t=1063s), Aman tried `4...Nc6 5.c4 Bc5` before developing the g8-knight. The bishop attacks the knight on d4. White could play `6.Nb3` but chose `6.Be3 Qb6 7.Nxc6`.

<a id="experiment"></a>

<div>
  <img src="assets/taimanov-v2/experiment.svg" alt="Do you have time to take on e3?, viewed from Black's side" width="480"/>
  <p><strong>After 7.Nxc6 in the second move order.</strong> The knight just left d4, opening the diagonal to e3. Take the bishop before taking the knight. The queen on b6 can follow the bishop all the way to e3 with check.</p>
</div>

`7...Bxe3 8.fxe3 Qxe3+ 9.Qe2 Qxe2+ 10.Bxe2 dxc6`

The checks bought time to recover the knight. [Aman describes the early bishop move as an experiment](https://www.youtube.com/watch?v=7-KMxSoZmCQ&t=1385s).

### Which piece comes out first?

<a id="bind-knight"></a>

<div>
  <img src="assets/taimanov-v2/bind-knight.svg" alt="After 5.c4 the g8-knight can attack e4 before the bishop moves, viewed from Black’s side" width="480"/>
  <p><strong>After 5.c4.</strong> Look at the knight on b1. It can defend e4 from c3, but then Black’s bishop has a target on c3. That’s the point of attacking e4 before bringing out the bishop.</p>
</div>

- [Part 20, 7:20](https://www.youtube.com/watch?v=wJJyrA4sVdc&t=440s). Aman plays `5...Nf6 6.Nc3 Bc5`. White chases the bishop with `7.Nb3`, but after `7...Bb4 8.Bd3 Bxc3+ 9.bxc3` White has doubled c-pawns.
- [Part 21, 28:16](https://www.youtube.com/watch?v=RHQtDupeDqM&t=1696s). White played c4 on move three and reached the same diagram with `4.d4 cxd4 5.Nxd4`. Aman recalls the earlier game and tries `5...Bc5` immediately. This time White chooses `6.Nb5`, and Black returns to familiar ground with `6...Nf6 7.N1c3 d6 8.Bg5 a6`.

## 9. The Bowdler Attack with 3.Bc4

White puts the bishop on c4 to attack f7. The e6-pawn blocks the diagonal. Black can gain time against the bishop from two different directions.

<a id="bowdler"></a>

<div>
  <img src="assets/taimanov-v2/bowdler.svg" alt="Gain time against the early bishop, viewed from Black's side" width="480"/>
  <p><strong>After 1.e4 c5 2.Nf3 e6 3.Bc4 a6 4.Nc3.</strong> The a6-pawn supports <code>4...b5</code>. After <code>5.Bd3 Nc6</code> Black has gained space and made room for the bishop on b7.</p>
</div>

[Watch where the bishop goes next](https://www.youtube.com/watch?v=hyT1Ps8uJPw&t=611s). White spent a third move on it with `7.Be2`. By move nine Black had the queen on c7, the bishop on b7 and a rook on c8.

<a id="center-push"></a>

<div>
  <img src="assets/taimanov-v2/center-push.svg" alt="The bishop can be hit from the center, viewed from Black's side" width="480"/>
  <p><strong>After 1.e4 c5 2.Bc4 e6 3.d3 a6 4.c3.</strong> The move <code>4...d5</code> hits the bishop and the e4-pawn together. Even after <code>5.exd5 exd5</code>, the bishop is still attacked. White has also blocked the b1-knight's favourite square.</p>
</div>

[Against mogojis](https://www.youtube.com/watch?v=hxti5LTkmAQ&t=266s), `6.Bb3 Nf6` completed the idea. Black developed a knight while White was moving the bishop again.

### When a4 stops the b-pawn

White sometimes prevents `...b5` with `a4`. Look at the queen before deciding whether to break in the centre.

`2.Bc4 e6 3.Qe2 a6 4.a4 Nc6 5.Nf3 d6 6.c3 Nf6 7.d4 cxd4 8.cxd4`

<a id="fork"></a>

<div>
  <img src="assets/taimanov-v2/fork.svg" alt="The center opens after a4, viewed from Black's side" width="480"/>
  <p><strong>After 8.cxd4.</strong> Black tried <code>8...Nxe4</code>. If the queen takes the knight, she lands on e4. The d-pawn can then fork her and the bishop on c4.</p>
</div>

[The game](https://www.youtube.com/watch?v=_qa3jahCbOk&t=625s) went `9.Qxe4 d5 10.Bxd5 Qxd5 11.Qxd5 exd5`. Count the pawns after the queens come off. Black is one up. Check `9.d5` as well. White can decline the knight and keep the game level.

## 10. The Alapin with 2.c3

<a id="alapin"></a>

<div>
  <img src="assets/taimanov-v2/alapin.svg" alt="The Alapin starts with an attack on e4, viewed from Black's side" width="480"/>
  <p><strong>After 1.e4 c5 2.c3.</strong> White wants a pawn centre with <code>d4</code>. The pawn on c3 prevents <code>Nc3</code>, so start by attacking e4 with <code>2...Nf6</code>. After <code>3.e5</code>, the knight has d5.</p>
</div>

[The Alapin game](https://www.youtube.com/watch?v=6qsNO9pSxrk&t=658s) continued `3...Nd5 4.d4 cxd4 5.cxd4`. Remember this position. The Smith-Morra can bring you to exactly the same board.

<a id="convergence"></a>

<div>
  <img src="assets/taimanov-v2/convergence.svg" alt="The Alapin and Morra reach the same position, viewed from Black's side" width="480"/>
  <p><strong>After 5.cxd4, Black to move.</strong> White has a pawn chain from d4 to e5. The knight is already in front of the d-pawn. With <code>5...d6</code> Black attacks the front of the chain before White can reinforce it with f4.</p>
</div>

In the Alapin game, `6.Nf3 Nc6 7.Nc3 dxe5 8.dxe5 Nxc3 9.Qxd8+ Kxd8` left the d-file open. As in the Bind, Black can accept a queen exchange even though the king has to recapture.

## 11. Smith-Morra, Bb5 and f4 systems

### The Smith-Morra Gambit

<a id="morra"></a>

<div>
  <img src="assets/taimanov-v2/morra.svg" alt="The same position by a different route, viewed from Black's side" width="480"/>
  <p><strong>After 1.e4 c5 2.d4 cxd4 3.c3.</strong> Leave the pawn on d4 and play <code>3...Nf6</code>. After <code>4.e5 Nd5 5.cxd4</code>, compare the pawn centre and the knight on d5 with the previous board.</p>
</div>

All four direct gambit offers met `3...Nf6`. Three reached the Alapin. In the [fourth game](https://www.youtube.com/watch?v=ow18vBxAfeg&t=1149s), `4.Qf3 Nc6 5.Bc4 Ne5` forked queen and bishop.

<a id="delay"></a>

<div>
  <img src="assets/taimanov-v2/delay.svg" alt="What changes if you postpone d6?, viewed from Black's side" width="480"/>
  <p><strong>Back at 5.cxd4.</strong> The green arrow shows the move played against MikudaisukiMikudaisuki. The blue arrow shows the earlier attack on e5 that Aman considered afterwards. The difference is whether White gets time for f4.</p>
</div>

- [With 5...d6](https://www.youtube.com/watch?v=AryqJhmUfBs&t=396s), `6.Nc3 Nxc3 7.bxc3 dxe5` removed the advanced pawn.
- [With 5...e6](https://www.youtube.com/watch?v=6dRhxym3YRo&t=1252s), `6.Nc3 Nxc3 7.bxc3 d6 8.f4` left it defended by two pawns.

### The Wing Gambit

[Part 20, 16:51](https://www.youtube.com/watch?v=wJJyrA4sVdc&t=1011s) starts with `1.e4 c5 2.b4`. White wants the c-pawn to leave the centre. Aman plays `2...d5` first. After `3.exd5 cxb4 4.c4`, the b4-pawn can take en passant with `4...bxc3`. White played `5.dxc3`. The [engine review](../sources/taimanov-v2-validation.md#g150-review) favours `4...e6` over the en passant capture. If Black does take, White can develop a piece with `5.Nxc3`.

### An early Bb5

<a id="backup"></a>

<div>
  <img src="assets/taimanov-v2/backup.svg" alt="Bb5 when the knight is already on c6, viewed from Black's side" width="480"/>
  <p><strong>After 2.Nf3 e6 3.Nc3 Nc6 4.Bb5.</strong> There is a pawn on d7 between the knight and the king. Black can prepare a piece recapture with <code>4...Nge7</code> and then ask the bishop to decide with <code>...a6</code>.</p>
</div>

[Against mariushawk](https://www.youtube.com/watch?v=AryqJhmUfBs&t=1662s), `5.O-O a6 6.Bxc6 Nxc6 7.d4 cxd4 8.Nxd4 Be7` brought the second knight to c6 and freed e7 for the bishop. If the bishop retreats, [the knight can go to g6 instead](../sources/taimanov-v2.md#g125).

### White supports e5 with f4

`2.Nc3 e6 3.Bc4 a6 4.a3 b5 5.Ba2 Bb7 6.d3 Nc6 7.f4`

<a id="retreat"></a>

<div>
  <img src="assets/taimanov-v2/retreat.svg" alt="Make room for the knight before e5, viewed from Black's side" width="480"/>
  <p><strong>After 7.f4.</strong> Before playing <code>...Nf6</code>, decide where the knight will go if White pushes e5. Black played <code>7...d6</code>, controlling e5 and clearing d7 for the knight.</p>
</div>

[The game continued](https://www.youtube.com/watch?v=_oWSz_yD7H8&t=1778s) `8.Nf3 Nf6 9.O-O Be7 10.h3 d5 11.e5 Nd7`. The d-pawn has moved again to block the a2-bishop's diagonal. Go back to the diagram and check `7...Qh4+` too. The f-pawn has left the king exposed.

## 12. The knight on b3

Go back to [the knight on e5](#pivot). Black would like to play `...Nc4` and recapture on c4 with the rook. Before putting the rook there, look at the knight on b3.

[Against ilankuni](../sources/taimanov-v2.md#g119), play continued `11.f3 d6 12.Rc1 Rc8 13.Qe2 Be7 14.Qf2 O-O 15.Bb6 Qb8 16.Bd4 Nc4 17.Bxc4 Rxc4`.

<a id="rook-chase"></a>

<div>
  <img src="assets/taimanov-v2/rook-chase.svg" alt="White can chase the rook via a5, viewed from Black's side" width="480"/>
  <p><strong>After 17...Rxc4.</strong> White has driven the queen off c7 and exchanged the knight on c4. Now <code>18.Na5</code> attacks the rook on c4 and the bishop on b7 at the same time.</p>
</div>

Black found `18...Rc7` to guard b7. After `19.Bb6 Rd7 20.Nxb7 Rxb7`, the knight that seemed out of play on b3 had exchanged itself for the Taimanov bishop. Whenever you put a rook on c4, check whether a white knight can attack it from a5.

## 13. Recurring tactical themes

### Exchange on d4 before taking on b5

<a id="sacrifice"></a>

<div>
  <img src="assets/taimanov-v2/sacrifice.svg" alt="An exchange before taking the bishop, viewed from Black's side" width="480"/>
  <p><strong>After 6.Be3 a6 7.Bc4 b5 8.Bxb5.</strong> Start with <code>8...Nxd4</code>. If White recaptures with the bishop, <code>9.Bxd4 axb5</code> leaves only the c3-knight available to take on b5.</p>
</div>

[Against somefili](https://www.youtube.com/watch?v=DU-1JCpGgjk&t=272s), `10.Nxb5` cleared the a5–e1 diagonal. Black played `10...Qa5+ 11.Nc3 Nf6`. White had to bring the knight back while Black developed a piece. Check the square of White's king before using this idea against a player who has already castled.

### The mate on h2

`2.Nf3 e6 3.Nc3 Nc6 4.Bc4 a6 5.a3 b5 6.Ba2 Bb7 7.d3 Qc7 8.O-O Nf6 9.h3 h5 10.Bg5`

<a id="mate"></a>

<div>
  <img src="assets/taimanov-v2/mate.svg" alt="The defender that must stay on f3, viewed from Black's side" width="480"/>
  <p><strong>After 10.Bg5.</strong> The h5-pawn supports <code>10...Ng4</code>. The knight will guard h2 and the queen can reach it from c7. Only the knight on f3 is keeping the queen out.</p>
</div>

[White played 11.Ne1](https://www.youtube.com/watch?v=kANOsU8pcwI&t=1153s) and `11...Qh2#` ended the game. Try `11.Ne2` with the other knight and the guard stays on f3. Compare [the position before and after the knight moves](taimanov-v2-comparison.md#9-the-h-pawn-in-attack).

### The mate on g2

Return to [the queen recapture on c6](#battery). After `13...Qxe4 14.c3 Bd6 15.Qxg7 Be5`, the white queen is attacking the rook on h8. She also has a defensive job.

<a id="battery-finish"></a>

<div>
  <img src="assets/taimanov-v2/battery-finish.svg" alt="The knight blocks its own queen, viewed from Black's side" width="480"/>
  <p><strong>After 16.Ng3.</strong> The white queen on g7 was guarding g2 all the way down the file. The knight has stepped in front of her. Black finishes with <code>16...Qxg2#</code>. The bishop on b7 protects the queen along the diagonal that opened on move nine.</p>
</div>

## 14. Structures and endgames

### What became of the b-pawn?

Follow the [early recapture on c6](#exchange) through the queen trade on c3. The b-pawn went from b7 to c6 to d5. Thirty moves into the game it is still doing useful work.

<a id="ending"></a>

<div>
  <img src="assets/taimanov-v2/ending.svg" alt="The central pawns advance in the ending, viewed from Black's side" width="480"/>
  <p><strong>After 35.Rxh4 e5 36.Kf1 d4.</strong> The pawn on e5 protects the pawn on d4. White's king wants to blockade it on d3. Black can use the open c-file to get behind the king.</p>
</div>

[Watch the rook and bishop](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=960s). Play continued `37.Ke2 Rc3` and later `40.Rh6 Bf3+ 41.Kd2 e4`. The bishop check made time for the second pawn to advance.

### Two connected passed pawns

[The early bishop move in the Bind](#experiment) led to a queen exchange on move nine. Both pairs of rooks were gone by move 21. Now compare the two central pawns above with the two passers below.

<a id="promotion"></a>

<div>
  <img src="assets/taimanov-v2/promotion.svg" alt="The e-pawn supports the advance to f3, viewed from Black's side" width="480"/>
  <p><strong>After 41.Bf5 Bxg2 42.Kc3 e4.</strong> The pawns are side by side. Black wants to play <code>...f3+</code> while the e4-pawn can still protect f3. The gold circle marks the promotion square.</p>
</div>

[Follow the checks](https://www.youtube.com/watch?v=7-KMxSoZmCQ&t=1340s). After `43.Kd2`, Black brought up the king with `43...Kd4`. After `44.Ke2 f3+ 45.Kf2 e3+ 46.Ke1 f2+ 47.Kd1 f1=Q+`, the white king had moved on every turn and never got in front of the pawns.

## 15. Practical play

Before defending an attacked rook, look at the squares the attacking queen can use to get out. Compare the mate on g2 with this much earlier raid against [smoothluke21](https://www.youtube.com/watch?v=DP0J6ooDWi4&t=802s).

`1.e4 c5 2.Qf3 Nc6 3.c3 e6 4.d3 d5 5.exd5 exd5 6.Be2 Nf6 7.h3 h6 8.Qg3 Bd6 9.Qxg7`

<a id="trap"></a>

<div>
  <img src="assets/taimanov-v2/trap.svg" alt="The rook can attack sideways, viewed from Black's side" width="480"/>
  <p><strong>After 9.Qxg7.</strong> The move <code>...h6</code> cleared h7. The rook can attack sideways with <code>9...Rh7</code>. Follow the diagonal from d6 through e5 and f4. The bishop covers the square the queen came from.</p>
</div>

The game ended with `10.Qg3 Bxg3`. White could have recovered some material with `10.Bxh6 Rxg7 11.Bxg7`. The lesson is to check where the queen can go before chasing her.

## 16. Practical checklist

1. Where is White's c-pawn? On c3 it blocks a knight. On c4 it restrains both `...b5` and `...d5`.
2. If White plays `Nb5`, is my queen already on c7?
3. Before `...Nf6`, where will the knight go after `e5`?
4. If I exchange on d4, can I attack the piece that takes back?
5. After `Nxc6`, can I build a centre with `...bxc6` or put the queen in front of the b7-bishop?
6. Who protects e4? Can I remove a defender with `...b4` or `...Bb4`?
7. If White castles long, can I play `...b4` first? Is the g-pawn still on g2 or already on g4?
8. If White castles short, who is guarding h2 and g2?

For a second pass, compare [the two speedruns](taimanov-v2-comparison.md) and play through the [26 annotated chapters](../pgn/taimanov-v2-repertoire.pgn). The [game index](../sources/taimanov-v2.md) links each score to its episode. The video links above go to the game or the relevant discussion. The [analysis notes](../sources/taimanov-v2-validation.md) separate played moves from alternatives.
