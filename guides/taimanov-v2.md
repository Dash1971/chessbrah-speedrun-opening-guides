# The Taimanov Sicilian, as Aman Hambleton plays it · V2

[One-page cheat sheet](taimanov-v2-cheat-sheet.pdf) · [What changed from V1](taimanov-v2-comparison.md) · [23 study chapters](../pgn/taimanov-v2-repertoire.pgn) · [101 complete games](../pgn/taimanov-v2-games.pgn) · [Video index](../sources/taimanov-v2.md)

**Start with** `1.e4 c5 2.Nf3 e6 3.d4 cxd4 4.Nxd4 Nc6 5.Nc3 Qc7`. The queen supports the knight and looks toward h2. Leave the d-pawn flexible until you know what White is doing. Only 15 of the 101 games in [Chessbrah’s second run](https://www.youtube.com/playlist?list=PLNfP7MHfyP-0) reached this exact position, including transpositions. Learn how to handle the deviations early.

## Cheat sheet

| What White did | What to look for as Black | Study |
| --- | --- | --- |
| Played `c3` early | Attack e4 with `...Nf6`. After `e5`, centralize with `...Nd5`. The Smith–Morra can lead to the same board. | [18–20](#alapin) |
| Played `Bc4` early | Start with `...e6`. Compare `...a6–b5` with a direct `...d5`. If `a4` stops the wing play, recheck the center. | [15–17](#mate) |
| Attacked the knight with `Bb5` | With the d-pawn still on d7, consider `...Nge7` to recapture on c6 with a piece. | [14](#backup) |
| Pushed `c4` | White controls b5 and d5. Pressure d4 with `...Bc5` and consider `...Qb6` against `Be3`. | [12–13](#bind) |
| Jumped to b5 | If the queen is attacked on c7, try `...Qb8`. If she is still on d8, consider `...d6`. | [10–11](#early-knight) |
| Played `6.Be3 a6 7.Be2` | Develop with `7...Nf6`. After `8.O-O`, challenge the defender of e4 with `...Bb4`. After `8.f3`, e4 is reinforced. | [1–3](#short) |
| Took on c6 | Early, consider `...bxc6` and `...d5`. Later, check whether `...Qxc6` puts the queen ahead of the b7-bishop. | [7–9](#center) |
| Committed to a pawn storm | Before g4, `...h5` can slow it down. After g4 and h5, prepare to meet g5 with `...h6`. Always compare `...b4` with tempo. | [4–6](#brake) |
| Brought the queen out or played `f4` | Attack the queen while developing. Before `...Nf6`, find the knight’s next square if White pushes e5. | [21–23](#queen) |

## How to practise

Play the [study PGN](../pgn/taimanov-v2-repertoire.pgn) up to each question. Choose your move, then compare the played line and any editorial alternatives. Each board shows **Black to move** from Black’s seat. Green marks a candidate move, blue a route or line of influence, and rings mark key squares. The diagram numbers follow study order. G-numbers identify games in the [archive index](../sources/taimanov-v2.md).

Each video link goes to a discussion or demonstration, sometimes in the review. The moves below are from the game score. The explanations are editorial. See [Stockfish checks and tactical caveats](../sources/taimanov-v2-validation.md) for alternatives.

## Open Sicilian move orders

<a id="short"></a>

### 1. The quiet route after Be2

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Be2 a6 7. O-O`

**White has castled short. How will you activate the c8-bishop and a8-rook?**

<img src="assets/taimanov-v2/short.svg" width="390" alt="G086, Black to move after 7.O-O. The quiet route after Be2"/>

**Played** · `7...b5 8.a3 Bb7 9.Be3 Rc8 10.Qd2 Nf6`

The pawn buys space and opens b7. White spends a tempo discouraging ...b4, so Black has time to put the a8-rook behind the queen. The knight on c6 still blocks both the c-file and the bishop. A later exchange or ...Ne5 can clear both lines at once.

[G086 · Nooryak](../sources/taimanov-v2.md#g086) · [Part 10 at 15:23](https://www.youtube.com/watch?v=R2ZNByopD7I&t=923s) · [Full game](https://www.chess.com/game/live/5b05298a-a195-11f1-8acf-f45fe701000f)

<a id="sacrifice"></a>

### 2. An exchange before taking the bishop

`1. e4 c5 2. Nc3 e6 3. Nf3 Nc6 4. d4 cxd4 5. Nxd4 Qc7 6. Be3 a6 7. Bc4 b5 8. Bxb5`

**The bishop just took on b5. Can you make White recapture on d4 before you take it?**

<img src="assets/taimanov-v2/sacrifice.svg" width="390" alt="G025, Black to move after 8.Bxb5. An exchange before taking the bishop"/>

**Played** · `8...Nxd4 9.Bxd4 axb5 10.Nxb5 Qa5+ 11.Nc3 Nf6`

Move the c6-knight with tempo. After the exchange, the knight that can take on b5 comes from c3. That vacates the checking diagonal a5–b4–c3–d2–e1. White has to spend a turn dealing with the check, and Black can develop.

[G025 · somefili](../sources/taimanov-v2.md#g025) · [Part 1 at 4:32](https://www.youtube.com/watch?v=DU-1JCpGgjk&t=272s) · [Full game](https://www.chess.com/game/live/fa631d28-94ef-11f1-8e46-b30bd501000f)

<a id="bishop"></a>

### 3. Be3 before Be2 changes the order

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Be3 a6 7. Be2 Nf6 8. O-O`

**White played Be3 and Be2, then castled. Which defender of e4 can Black attack?**

<img src="assets/taimanov-v2/bishop.svg" width="390" alt="G117, Black to move after 8.O-O. Be3 before Be2 changes the order"/>

**Played** · `8...Bb4 9.Nxc6 bxc6 10.Qd4 c5 11.Qd3 Bb7`

Start one move earlier. After 6.Be3 a6 7.Be2, Aman chose 7...Nf6 in all four games that reached this position. Against 8.O-O the bishop can now lean on c3. With the king on g1, the c3-knight is free to move. Here the new c6-pawn attacked the queen on its way to c5 and let the bishop out behind it.

[G117 · Adhru](../sources/taimanov-v2.md#g117) · [Part 15 at 21:47](https://www.youtube.com/watch?v=_qa3jahCbOk&t=1307s) · [Full game](https://www.chess.com/game/live/e4b5e614-ba97-11f1-9a2c-ece1e601000f)

## When White attacks on the kingside

<a id="brake"></a>

### 4. Stop the pawn before it moves

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Be3 a6 7. Be2 Nf6 8. f3 Be7 9. Qd2 b5 10. O-O-O Bb7 11. Rhg1`

**White has a rook on g1 but the pawn is still on g2. Which square can Black contest?**

<img src="assets/taimanov-v2/brake.svg" width="390" alt="G103, Black to move after 11.Rhg1. Stop the pawn before it moves"/>

**Played** · `11...h5 12.Bf4 Ne5 13.h3 h4 14.g4 hxg3 15.Rxg3`

The h-pawn first controls g4, then moves beside the pawn’s two-square path. When White finally pushes g2–g4, Black takes en passant on g3. That second idea lasts for one move only. Also calculate 11...b4 against the c3-knight before choosing the slower defensive move.

[G103 · Im_Just_That_Guy3](../sources/taimanov-v2.md#g103) · [Part 13 at 13:18](https://www.youtube.com/watch?v=kANOsU8pcwI&t=798s) · [Full game](https://www.chess.com/game/live/00a51036-b6d6-11f1-a6ac-8eeeee01000f)

<a id="hook"></a>

### 5. When g4 is already on the board

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Be3 a6 7. Be2 Nf6 8. f3 b5 9. Qd2 Bb7 10. g4 Ne5 11. h4 Rc8 12. Bf4 d6 13. h5`

**The white pawns have reached h5 and g4. How can the h-pawn meet g5?**

<img src="assets/taimanov-v2/hook.svg" width="390" alt="G118, Black to move after 13.h5. When g4 is already on the board"/>

**Played** · `13...h6 14.g5 hxg5 15.Bxg5 Rxh5 16.Rxh5 Nxh5 17.O-O-O Nc4`

The h5-square is occupied. Black uses h6 to meet g5 and the h-file opens after the exchange. Count the attackers on h5 before grabbing the pawn. The f6-knight can recapture there, while its partner on e5 can reach c4 with tempo.

[G118 · Agussyaah](../sources/taimanov-v2.md#g118) · [Part 15 at 32:44](https://www.youtube.com/watch?v=_qa3jahCbOk&t=1964s) · [Full game](https://www.chess.com/game/live/2fad4333-ba9a-11f1-b492-d9079701000f)

<a id="race"></a>

### 6. The a-file after long castling

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Be3 a6 7. Qd2 Nf6 8. O-O-O b5 9. f3`

**White just played f3. What will you do about g4, and what happens if the bishop takes on b5?**

<img src="assets/taimanov-v2/race.svg" width="390" alt="G146, Black to move after 9.f3. The a-file after long castling"/>

**Played** · `9...h5 10.Bxb5 axb5 11.Ndxb5 Qb8`

Aman slowed g4. The sacrifice on b5 opened the a-file toward White’s king. Follow the rook from a8 to a2, then watch 15.Nd6+ Qxd6 16.Qxd6 Ra1+. That check gives the b4-bishop a turn to take the queen on d6. The tactic depends on the bishop and the open file, not just the castling direction.

[G146 · yuluzes](../sources/taimanov-v2.md#g146) · [Part 19 at 36:03](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=2163s) · [Full game](https://www.chess.com/game/live/7dbc715b-c369-11f1-b809-a9c32901000f)

## Three decisions on c6

<a id="center"></a>

### 7. The queen can take, but should it?

`1. e4 c5 2. Nf3 e6 3. Nc3 Nc6 4. d4 cxd4 5. Nxd4 Qc7 6. Nxc6`

**The queen is on c7 and the bishop is still on c8. What would a pawn on c6 do for you?**

<img src="assets/taimanov-v2/center.svg" width="390" alt="G141, Black to move after 6.Nxc6. The queen can take, but should it?"/>

**Played** · `6...bxc6 7.Bd3 d5 8.O-O Nf6 9.exd5 cxd5`

The new c-pawn supports d5, then replaces the d-pawn. Look at the result. Black has e6 and d5 as a pawn chain, a free d7-square for the c8-bishop and a half-open b-file for the rook. The original black c-pawn was traded on d4.

[G141 · kingTT3](../sources/taimanov-v2.md#g141) · [Part 19 at 10:35](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=635s) · [Full game](https://www.chess.com/game/live/1bfcae5a-c35f-11f1-94d8-40057201000f)

<a id="advance"></a>

### 8. The same center with e5 locked in

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Nxc6 bxc6 7. Bd3 d5 8. O-O Nf6 9. Qe2 Be7 10. e5 Nd7 11. Bf4`

**White kept the e-pawn and advanced it. Do you want to chase the bishop or play on the b-file?**

<img src="assets/taimanov-v2/advance.svg" width="390" alt="G143, Black to move after 11.Bf4. The same center with e5 locked in"/>

**Played** · `11...g5 12.Bg3 h5 13.h3 Rb8 14.Rab1 Rb4`

The difference from the previous game is 9.Qe2 instead of 9.exd5. With e5 supported, the f6-knight has retreated to d7. The pawn chase gains time but leaves the king fewer shelters. The rook lift uses the half-open file created by the same sixth move. Aman eventually lost on time.

[G143 · babykisser](../sources/taimanov-v2.md#g143) · [Part 19 at 18:17](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=1097s) · [Full game](https://www.chess.com/game/live/19ce0b37-c366-11f1-a696-76c0b701000f)

<a id="battery"></a>

### 9. The bishop is already on b7

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Be3 a6 7. Bd3 b5 8. O-O Bb7 9. Nxc6`

**White waited until move nine to take on c6. Which recapture places the queen in front of the bishop?**

<img src="assets/taimanov-v2/battery.svg" width="390" alt="G144, Black to move after 9.Nxc6. The bishop is already on b7"/>

**Played** · `9...Qxc6 10.Qg4 Nf6 11.Qg3 b4 12.Ne2 Nxe4`

Compare the bishop on b7 with the undeveloped one in game G141. At first the knight on c3 and bishop on d3 both guard e4. Black develops the f6-knight and uses ...b4 to drive away one defender. After 13.Bxe4 Qxe4 the queen looks straight at g2 and the bishop protects her down the diagonal. Watch the finish before assuming a queen on g7 is winning for White.

[G144 · pikourou](../sources/taimanov-v2.md#g144) · [Part 19 at 25:25](https://www.youtube.com/watch?v=RMuVyhAfUVE&t=1525s) · [Full game](https://www.chess.com/game/live/23359d0e-c367-11f1-9651-fbb1b701000f)

## The two jumps to b5

<a id="early-knight"></a>

### 10. The knight arrived before the queen moved

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nb5 d6 6. c4 Nf6 7. N1c3 a6 8. Na3`

**White played Nb5 on move five and now has pawns on c4 and e4. How do you find a diagonal for your bishop?**

<img src="assets/taimanov-v2/early-knight.svg" width="390" alt="G130, Black to move after 8.Na3. The knight arrived before the queen moved"/>

**Played** · `8...b6 9.Be2 Bb7 10.O-O Be7 11.f3 O-O`

Go back to 5.Nb5. With the queen on d8 Black had time for 5...d6, taking the sting out of the jump to d6. White’s c-pawn now controls b5 and d5. A single step to b6 lets the bishop out without exchanging that pawn. Look for the later ...d5 break once the pieces are ready.

[G130 · terribleatchesss](../sources/taimanov-v2.md#g130) · [Part 17 at 22:32](https://www.youtube.com/watch?v=TYnLgh2OmXc&t=1352s) · [Full game](https://www.chess.com/game/live/e41b199e-bb8d-11f1-9c4d-f45fe701000f)

<a id="late-knight"></a>

### 11. The knight arrived with tempo

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. Nc3 Qc7 6. Ndb5`

**Now the queen is on c7. Where can she retreat and still guard d6?**

<img src="assets/taimanov-v2/late-knight.svg" width="390" alt="G109, Black to move after 6.Ndb5. The knight arrived with tempo"/>

**Played** · `6...Qb8 7.g3 a6 8.Nd4 Qc7`

Trace both round trips. The queen went c7–b8–c7 while the knight went d4–b5–d4. Only g3 and ...a6 remain as changes. Once White fianchettoes and castles, ...Nxd4 draws the queen onto a square where ...Bc5 gains time.

[G109 · Edylorram](../sources/taimanov-v2.md#g109) · [Part 14 at 18:00](https://www.youtube.com/watch?v=_oWSz_yD7H8&t=1080s) · [Full game](https://www.chess.com/game/live/cc808930-b87b-11f1-b596-8a56cc01000f)

## The Maróczy Bind

<a id="bind"></a>

### 12. A d-pawn recapture in the Bind

`1. e4 c5 2. Nf3 e6 3. c4 Nc6 4. Nc3 Nf6 5. d4 cxd4 6. Nxd4 Bc5 7. Nxc6`

**White has a pawn on c4 and Black has already developed the bishop to c5. Can you allow the queens to come off?**

<img src="assets/taimanov-v2/bind.svg" width="390" alt="G040, Black to move after 7.Nxc6. A d-pawn recapture in the Bind"/>

**Played** · `7...dxc6 8.Qxd8+ Kxd8 9.Bg5 e5`

The pawn on c4 makes the usual ...b5 harder. Recapturing from d7 opens the d-file and leaves a route for the c8-bishop. With queens traded, the king can step off d8 later. The bishop on c5 still bears down on f2. This is a concrete exception to the usual central plan.

[G040 · pogromca_792](../sources/taimanov-v2.md#g040) · [Part 3 at 18:19](https://www.youtube.com/watch?v=jX2RYCusphU&t=1099s) · [Full game](https://www.chess.com/game/live/ff47e7ac-95ce-11f1-aab9-2f273901000f)

<a id="experiment"></a>

### 13. Do you have time to take on e3?

`1. e4 c5 2. Nf3 e6 3. d4 cxd4 4. Nxd4 Nc6 5. c4 Bc5 6. Be3 Qb6 7. Nxc6`

**Your knight on c6 has gone. Can you force the issue somewhere else first?**

<img src="assets/taimanov-v2/experiment.svg" width="390" alt="G098, Black to move after 7.Nxc6. Do you have time to take on e3?"/>

**Played** · `7...Bxe3 8.fxe3 Qxe3+ 9.Qe2 Qxe2+ 10.Bxe2 dxc6`

White’s move opened the c5–d4–e3 diagonal. Take the bishop with the bishop first. On fxe3 the queen collects a pawn with check and the exchange of queens buys time to recover the knight. Aman describes the early 5...Bc5 as an experiment in the review at 23:05.

[G098 · Brunotheoc](../sources/taimanov-v2.md#g098) · [Part 12 at 17:43](https://www.youtube.com/watch?v=7-KMxSoZmCQ&t=1063s) · [Full game](https://www.chess.com/game/live/1c066015-b5f9-11f1-8cd6-ece1e601000f)

## Early bishops

<a id="backup"></a>

### 14. Bb5 when the knight is already on c6

`1. e4 c5 2. Nf3 e6 3. Nc3 Nc6 4. Bb5`

**The bishop attacks your knight. The d7-pawn still blocks the line to the king. How can you prepare a piece recapture?**

<img src="assets/taimanov-v2/backup.svg" width="390" alt="G124, Black to move after 4.Bb5. Bb5 when the knight is already on c6"/>

**Played** · `4...Nge7 5.O-O a6 6.Bxc6 Nxc6`

The knight on e7 stands ready to replace its partner. After 7.d4 cxd4 8.Nxd4 Black develops the bishop to e7. There is no hurry to put a queen on c7 where an eventual Nd5 could hit it. Compare G125, where the bishop retreats and Black chooses ...b5.

[G124 · mariushawk](../sources/taimanov-v2.md#g124) · [Part 16 at 27:42](https://www.youtube.com/watch?v=AryqJhmUfBs&t=1662s) · [Full game](https://www.chess.com/game/live/43132870-bab2-11f1-bb80-3022bd01000f)

<a id="mate"></a>

### 15. The defender that must stay on f3

`1. e4 c5 2. Nf3 e6 3. Nc3 Nc6 4. Bc4 a6 5. a3 b5 6. Ba2 Bb7 7. d3 Qc7 8. O-O Nf6 9. h3 h5 10. Bg5`

**White has castled short. The h-pawn is on h3. Which white piece is still guarding h2?**

<img src="assets/taimanov-v2/mate.svg" width="390" alt="G104, Black to move after 10.Bg5. The defender that must stay on f3"/>

**Played** · `10...Ng4 11.Ne1 Qh2#`

The h5-pawn backs the knight on g4. The knight protects h2 and the queen has a clear route from c7. White’s knight on f3 could still capture a queen on h2, but 11.Ne1 removes that guard. This miniature is a pattern to recognise. It does not force White to oblige. Try 11.Ne2 with the other knight.

[G104 · lucasluke00](../sources/taimanov-v2.md#g104) · [Part 13 at 19:13](https://www.youtube.com/watch?v=kANOsU8pcwI&t=1153s) · [Full game](https://www.chess.com/game/live/23ecc76e-b6d7-11f1-bb80-3022bd01000f)

<a id="fork"></a>

### 16. The center opens after a4

`1. e4 c5 2. Bc4 e6 3. Qe2 a6 4. a4 Nc6 5. Nf3 d6 6. c3 Nf6 7. d4 cxd4 8. cxd4`

**White stopped ...b5 with a4, then built a center. Can the knight take a defended pawn?**

<img src="assets/taimanov-v2/fork.svg" width="390" alt="G115, Black to move after 8.cxd4. The center opens after a4"/>

**Played** · `8...Nxe4 9.Qxe4 d5 10.Bxd5 Qxd5 11.Qxd5 exd5`

The queen on e2 is the key. After she takes the knight, ...d5 forks her and the bishop on c4. White’s bishop can remove the forking pawn, but the queens then come off and Black regains the piece. Count the pawns too. Black emerges a pawn ahead in the game. White can resist with 9.d5 instead of taking the knight.

[G115 · MuradAlzubi87](../sources/taimanov-v2.md#g115) · [Part 15 at 10:25](https://www.youtube.com/watch?v=_qa3jahCbOk&t=625s) · [Full game](https://www.chess.com/game/live/b8a408db-ba94-11f1-9e49-30204801000f)

<a id="center-push"></a>

### 17. The bishop can be hit from the center

`1. e4 c5 2. Bc4 e6 3. d3 a6 4. c3`

**White has just played c3 with a bishop on c4. Which pawn move attacks both bishop and center?**

<img src="assets/taimanov-v2/center-push.svg" width="390" alt="G088, Black to move after 4.c3. The bishop can be hit from the center"/>

**Played** · `4...d5 5.exd5 exd5 6.Bb3 Nf6`

There are two ways to chase a bishop from c4. The familiar ...b5 gains space on the wing. Here ...d5 also challenges e4. Black’s e-pawn takes over on d5, so the bishop is still attacked after the exchange. White’s c-pawn occupies the natural square of the b1-knight.

[G088 · mogojis](../sources/taimanov-v2.md#g088) · [Part 11 at 4:26](https://www.youtube.com/watch?v=hxti5LTkmAQ&t=266s) · [Full game](https://www.chess.com/game/live/29c4d80f-b2ca-11f1-baf2-8a56cc01000f)

## The Alapin and the Smith–Morra

<a id="alapin"></a>

### 18. The Alapin starts with an attack on e4

`1. e4 c5 2. c3`

**White played c3 on move two. How can Black make use of the fact that Nc3 is unavailable?**

<img src="assets/taimanov-v2/alapin.svg" width="390" alt="G036, Black to move after 2.c3. The Alapin starts with an attack on e4"/>

**Played** · `2...Nf6 3.e5 Nd5 4.d4 cxd4 5.cxd4 d6`

Attack e4 first. If it advances, the knight can use d5. Trade on d4, then chip away at the pawn on e5 with ...d6. In this game the two d-pawns disappear from the file, and Black accepts a queen trade. Play the next chapter and compare positions after White’s fifth move.

[G036 · YA-EBBAL-SEBYA](../sources/taimanov-v2.md#g036) · [Part 2 at 10:58](https://www.youtube.com/watch?v=6qsNO9pSxrk&t=658s) · [Full game](https://www.chess.com/game/live/6374d462-9502-11f1-90cc-625e5f01000f)

<a id="morra"></a>

### 19. The same position by a different route

`1. e4 c5 2. d4 cxd4 3. c3`

**White offers a pawn on c3. How do you reach a position you already know?**

<img src="assets/taimanov-v2/morra.svg" width="390" alt="G121, Black to move after 3.c3. The same position by a different route"/>

**Played** · `3...Nf6 4.e5 Nd5 5.cxd4 d6 6.Nc3 Nxc3 7.bxc3 dxe5`

Do not spend a tempo collecting the gambit pawn if you want the Alapin structure. Black threatens e4 instead. On move five the board is identical to G036, including the side to move. White need not push e5. G079 took a different path with 4.Qf3 Nc6 5.Bc4 Ne5.

[G121 · ElvisALBANIA](../sources/taimanov-v2.md#g121) · [Part 16 at 6:36](https://www.youtube.com/watch?v=AryqJhmUfBs&t=396s) · [Full game](https://www.chess.com/game/live/3f7b91a1-baac-11f1-9e49-30204801000f)

<a id="delay"></a>

### 20. What changes if you postpone d6?

`1. e4 c5 2. d4 cxd4 3. c3 Nf6 4. e5 Nd5 5. cxd4`

**You have reached the same position again. What does White gain if you delay the attack on e5?**

<img src="assets/taimanov-v2/delay.svg" width="390" alt="G136, Black to move after 5.cxd4. What changes if you postpone d6?"/>

**Played** · `5...e6 6.Nc3 Nxc3 7.bxc3 d6 8.f4 Qc7`

The extra tempo lets White reinforce e5 with f4 in this line. Black is still in the game, but the center takes more work to break down. In the review Aman considers bringing ...d6 forward. Compare the actual capture on e5 in G121.

[G136 · MikudaisukiMikudaisuki](../sources/taimanov-v2.md#g136) · [Part 18 at 20:52](https://www.youtube.com/watch?v=6dRhxym3YRo&t=1252s) · [Full game](https://www.chess.com/game/live/891181e5-bc44-11f1-a3d5-fa8da001000f)

## Queen moves and the e5 push

<a id="queen"></a>

### 21. The square the queen just left

`1. e4 c5 2. Nc3 e6 3. d4 cxd4 4. Qxd4 Nc6 5. Qa4 a6 6. Qc4`

**White retreated from a4 to c4. Why is this a better moment for the pawn advance?**

<img src="assets/taimanov-v2/queen.svg" width="390" alt="G068, Black to move after 6.Qc4. The square the queen just left"/>

**Played** · `6...b5 7.Qe2 Bb7 8.Nf3 Rc8`

On a4 the queen could punish a premature pawn push. Try the alternative `6.Nf3 b5? 7.Bxb5 axb5 8.Qxa8`. The a-pawn has moved out of the way and the rook falls. In the game, `6.Qc4` took the queen off the a-file. Black gained a tempo with ...b5, developed the bishop and put the rook on the c-file.

[G068 · RML4589](../sources/taimanov-v2.md#g068) · [Part 7 at 22:16](https://www.youtube.com/watch?v=Nk7PqmANDw8&t=1336s) · [Full game](https://www.chess.com/game/live/f92de715-9c14-11f1-9e5c-2e6ccd01000f)

<a id="retreat"></a>

### 22. Make room for the knight before e5

`1. e4 c5 2. Nc3 e6 3. Bc4 a6 4. a3 b5 5. Ba2 Bb7 6. d3 Nc6 7. f4`

**White has played f4 behind e4. Where will your knight go if e5 hits it?**

<img src="assets/taimanov-v2/retreat.svg" width="390" alt="G112, Black to move after 7.f4. Make room for the knight before e5"/>

**Played** · `7...d6 8.Nf3 Nf6 9.O-O Be7 10.h3 d5 11.e5 Nd7`

Check 7...Qh4+ first while the f-pawn is away. Aman instead spends a move on ...d6 before ...Nf6. It restrains e5 and clears d7. Later the pawn pushes again, attacking e4 and closing the a2-bishop’s diagonal toward f7. When e5 comes, the knight has a retreat behind the center.

[G112 · guillermocardet](../sources/taimanov-v2.md#g112) · [Part 14 at 29:38](https://www.youtube.com/watch?v=_oWSz_yD7H8&t=1778s) · [Full game](https://www.chess.com/game/live/91b2e16a-b880-11f1-9e49-30204801000f)

<a id="trap"></a>

### 23. The rook can attack sideways

`1. e4 c5 2. Qf3 Nc6 3. c3 e6 4. d3 d5 5. exd5 exd5 6. Be2 Nf6 7. h3 h6 8. Qg3 Bd6 9. Qxg7`

**White took on g7. The bishop controls g3. How can you chase the queen without moving the king?**

<img src="assets/taimanov-v2/trap.svg" width="390" alt="G074, Black to move after 9.Qxg7. The rook can attack sideways"/>

**Played** · `9...Rh7 10.Qg3 Bxg3`

The earlier ...h6 cleared h7. The rook attacks sideways, and the bishop on d6 guards g3 through e5 and f4. The game ends after the bishop takes the retreating queen. In analysis White can instead give up the queen for material with 10.Bxh6 Rxg7 11.Bxg7.

[G074 · smoothluke21](../sources/taimanov-v2.md#g074) · [Part 8 at 13:22](https://www.youtube.com/watch?v=DP0J6ooDWi4&t=802s) · [Full game](https://www.chess.com/game/live/05233615-9c26-11f1-baaf-6cfd2201000f)
