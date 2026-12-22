# The London System, as Aman Hambleton Plays It

A practical guide to Aman's London speedrun: develop the f4-bishop, choose the right centre, keep the pieces coordinated, and attack only when the position supports it. The useful lesson is how he changes the setup when Black changes the problem.

[Original 18-part series](https://www.youtube.com/playlist?list=PLUjxDD7HNNTiljFCufDXDSjEQH1cIdbSx) · [130 recovered games](../pgn/london-system-games.pgn) · [22 annotated study chapters](../pgn/london-system-repertoire.pgn) · [Sources and complete game index](../sources/london-system.md) · [Stockfish findings](../sources/london-system-validation.md)

**Corpus and scope.** The games were recovered directly from Chess.com's public archives. Aman used **systemplayer** in the videos; the historical account is now **systematic**. This collection contains the 130 five-minute games with White from the matched first game on June 30, 2022 through the finale game on August 18. It excludes 23 earlier games before the rating reset, an intervening bullet session, Black's games and later activity. The archive records 2498 after the last game. Full provenance, episode windows and the limits of video matching are in the source index.

The guide draws on selected teaching passages across all 18 recovered caption tracks, PGN replay and Stockfish 18 analysis. It is an editorial synthesis. In-guide video links locate teaching passages. Both PGNs also embed verified game/review-point links with explicit precision labels; those timestamps are not exact game starts. All 44 boards show White’s side. Four show alternative lines from games 56 and 59, labelled as analysis. The other 40 show positions from the games. Arrows show candidate moves, pressure or plans, sometimes requiring preparation. A board depicting a mistake is a warning. Study chapters end at `*` because they are excerpts; the complete game scores retain their actual results.

## Guide map

- **First decisions:** [the opening tree](#1-the-first-decision-is-blacks-centre), [piece placement and move order](#2-the-pieces-have-jobs-and-the-order-matters).
- **Main structures:** [c3](#3-c3-hold-d4-and-prepare-a-central-break), [c4](#4-c4-challenge-black-instead-of-building-a-smaller-centre), [c3 or c4 after castling?](#c3-or-c4-after-castling), [early queen pressure](#5-qb6-identify-which-position-you-actually-have), [recaptures](#6-a-recapture-is-a-structural-decision), [Bf4 or Bg3?](#leave-the-bishop-on-f4-or-play-bg3).
- **Making it work:** [the bishop](#7-preserve-the-bishop-when-it-is-worth-preserving), [when to play an early h3](#when-should-you-play-h3), [e4 and e5](#8-pawn-breaks-turn-development-into-play), [why Nc3 against …g6?](#why-play-nc3-against-g6), [when to play Nb5](#when-should-you-play-nb5), [d6 and g6](#10-d6-and-g6-the-e4-centre-and-queenside-castling), [coordination](#11-choose-the-queen-and-rook-squares-for-the-position), [sacrifices](#12-two-sacrifices-with-different-lessons).
- **Practice:** [non-London boundaries](#13-two-first-moves-that-change-the-repertoire), [study route](#14-a-practical-study-route), [checklist](#15-your-between-moves-checklist).

## 1. The first decision is Black's centre

Begin with `1.d4`, then usually `2.Bf4`. The bishop develops before e3 closes its diagonal. **Look at Black's first move before committing to Bf4.** Aman explicitly warns against premoving it in the [Part 4 review](https://www.youtube.com/watch?v=rwsumP3aq_I&t=3299s).

| Black's approach | Aman's recurring response | What you are trying to achieve |
| --- | --- | --- |
| `…d5`, `…e6`, then `…c5` | `e3`, `c3`, `Nd2`, `Ngf3`, often `Bd3` | Maintain d4, develop the queenside promptly, prepare e4 or Ne5. |
| Early `…Bf5` | Usually `c4`, `Nc3`, often `Qb3` | Challenge d5 and the b7-pawn the bishop no longer defends. |
| Early `…Nc6` in a d5 structure | Usually `c4` and `Nc3` | Use the time before Black can play an effective …c5. |
| Quiet moves with no immediate central pressure | Consider `c4`, `Nc3` | Gain useful space rather than automatically restrict yourself with c3. |
| Dutch Defence with `…f5`, `…Nf6` and either `…b6` or `…g6` | [h3 before Nf3](#why-play-h3-against-the-dutch) | Give the bishop a retreat on h2 in case of …Nh5. It can stay on f4 while you develop. |
| `…d6`, with the e-pawn ready to advance | Early `h3`, often `Bh2`, usually `Be2` | Avoid developing both bishops into an …e5-e4 tempo sequence. |
| `…d5` and `…g6` | Later episodes favor `Nc3`, `e3`, `h4` | Look for Nb5 to attack c7 with the f4-bishop. Use h4 to threaten h5. |
| `…d6` and `…g6` with White’s bishops on h2 and e2, knight on b1 and c-pawn on c2 | [Castle before deciding between c3 and c4](#c3-or-c4-after-castling) | Against …e5, leave c3 for the knight. Against …c5, support d4 with c3. |
| `…d6` and `…g6` with White’s e-pawn still on e2 | Early `Nc3`, often `e4`, `Qd2`, queenside castling | The knight on c3 defends e4. Take the space alongside your d4-pawn. |
| Early `…Qb6` | A concrete defense, counterattack or gambit | Check b2, d4, …c4 and …Nh5 before following a standard sequence. |
| `1…e5` | `2.dxe5`, then simple development | Leave the usual London and avoid defending the extra pawn at any cost. |
| `1…c5` | Usually `2.d5` | Take central space and enter a Benoni-type game. |

These are the teacher's practical defaults, not universal opening laws. In particular, “c3 against …c5” describes the main setup; it does not prohibit every later c4 break. The centre, development and tactical details can change.

## 2. The pieces have jobs, and the order matters

| Piece or pawn | Usual job | Reason to choose differently |
| --- | --- | --- |
| c1-bishop | Develop to f4 before e3; retreat to g3 or h2 | An exchange may improve a knight, open a file or remove an important defender. |
| b1-knight | d2 behind a c3-pawn; c3 after c4 or in an active fianchetto line | Do not obstruct the pawn break your position needs. |
| g1-knight | f3, often toward e5 | Delaying Nf3 keeps the queen's diagonal to h5 open. |
| f1-bishop | d3 against a stable d5 centre | Be2 is often better when …e5-e4 would attack Bd3 with tempo. |
| c-pawn | c3 for reinforcement; c4 for pressure and space | Preserve flexibility when Black has not committed its centre. |
| h-pawn | h3 provides h2 for the bishop | h4 belongs to a different, more aggressive plan; check the consequences. |
| Queen | b3 for queenside pressure; e2, f3 or b1 for coordination | A queen on c2 can be exposed on the c-file; an early queen sortie may cost time. |
| Rooks | Use an open or half-open file; lift a rook when the centre is stable | An attacking rook can leave a real weakness behind. |

The move order `Nd2` before `Ngf3` is particularly useful in the c3 setup. The queen on d1 still sees h5 along d1-e2-f3-g4-h5. An unprepared `…Nh5` may therefore lose the knight. [Aman explains this development order in Part 11.](https://www.youtube.com/watch?v=vyxK0vqxowo&t=29s)

<div>
  <img src="assets/london-system/diagram-02-queen-guard.svg" alt="Why Nd2 often precedes Nf3 — source game 60, ply 8, White-oriented board" width="480"/>
  <p><strong>Why Nd2 often precedes Nf3.</strong> After 4...Nh5?: the queen still sees h5 because the g1-knight has not gone to f3. Qxh5 wins the knight.</p>
</div>

Game 60 gives the direct example:

`1.d4 d5 2.Bf4 Nf6 3.e3 e6 4.Nd2 Nh5? 5.Qxh5`

Before taking on h5, trace the queen’s path through e2, f3 and g4. Is it clear? Then check whether Black can take your queen. [A pawn on g6 makes all the difference](#what-does-g6-change).

## 3. c3: hold d4 and prepare a central break

When Black plays …c5 against d4, Aman usually reinforces with c3 and brings the queenside pieces into play promptly. Before you follow suit, ask [where your play will come from](#where-will-your-play-come-from). The b1-knight goes to d2; the g1-knight follows to f3. Black's pressure on b2 or d4 can become awkward if White spends every tempo on the other wing. [Part 5 explains the development priority.](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=72s)

<div>
  <img src="assets/london-system/diagram-01-core-setup.svg" alt="The c3 and Nd2 setup — source game 25, ply 13, White-oriented board" width="480"/>
  <p><strong>The c3 and Nd2 setup.</strong> After 7.Bd3: c3 holds d4 and both knights are developed. The arrows show support for d4 and e4, not a recommendation to play Ne4 into the d5-pawn.</p>
</div>

Game 25 begins:

`1.d4 d5 2.Bf4 e6 3.e3 c5 4.c3 a6 5.Nd2 Nf6 6.Ngf3 Bd6 7.Bd3`

White has a coherent position, but Black has options. An exchange on d6, Ne5, e4 and castling are candidates; none is compulsory in every order. In the game Black pushes `…c4`, gaining queenside space but releasing the immediate pressure on d4. White retreats the bishop, exchanges on d6 and plays e4.

The c3-pawn is not the purpose of the opening. Its purpose is to make development and central play easier. Once the centre changes, the knight may reroute and the c-pawn may advance again.

After `…cxd4`, **exd4 is often the natural recapture**: the c3-pawn keeps supporting d4 and the e-file becomes half-open for White while Black retains an e-pawn. This is one of Aman's recurring preferences in the [Part 16 discussion](https://www.youtube.com/watch?v=klPQ8hPGCnU&t=1406s). Verify the actual threats before treating a preference as a rule.

Game 11 reaches that structure from a fianchetto setup: `9…cxd4 10.exd4`, followed by Re1. The half-open e-file matters because Black is preparing …e5; Black still has a pawn on that file. A rook belongs on a file for a reason, not merely because the square looks standard.

## 4. c4: challenge Black instead of building a smaller centre

Aman repeatedly chooses c4 when Black develops the light-squared bishop early, blocks the c-pawn with …Nc6, or spends time on moves that do not challenge the centre. The knight then usually develops to c3. [The Part 3 explanation makes the connection explicit.](https://www.youtube.com/watch?v=OidsHHg6Nm0&t=1242s)

### A. Against an early …Bf5

Black's bishop has left b7 behind. c4 challenges d5; Nc3 reinforces the pressure and supports e4; Qb3 may attack b7 and d5 together.

<div>
  <img src="assets/london-system/diagram-05-symmetry-c4.svg" alt="Challenge an early ...Bf5 — source game 2, ply 9, White-oriented board" width="480"/>
  <p><strong>Challenge an early ...Bf5.</strong> After 5.e4: ...dxc4 let White take central space while attacking the bishop on f5. Recover c4 and develop.</p>
</div>

Game 2 shows what can happen when Black takes on c4 without enough development:

`1.d4 d5 2.Bf4 Bf5 3.c4 dxc4 4.Nc3 Nc6 5.e4`

White attacks the bishop and gains central space, but Black can counter with **5…Qxd4** rather than retreat immediately. The checked response is **6.Qc2**, keeping active play before recovering material. The next tasks are development and king safety; e4 does not force a material gain. This is a concrete pawn investment, not permission to play e4 whenever you like.

The opponent can defend more carefully. In game 58, after `1.d4 Nf6 2.Bf4 d5 3.e3 Bf5 4.c4 c6 5.Nc3 e6 6.Qb3`, Black plays `6…Qc8`. Aman develops with Rc1 and Nf3 rather than inventing a forced attack. [He discusses this defense in Part 6.](https://www.youtube.com/watch?v=PqFwbmSvm38&t=385s)

<div>
  <img src="assets/london-system/diagram-07-symmetry-defense.svg" alt="Respect ...Qc8 as a defense — source game 58, ply 12, White-oriented board" width="480"/>
  <p><strong>Respect ...Qc8 as a defense.</strong> After 6...Qc8: b7 is defended without offering the queens an immediate b-file confrontation. Develop; there is no automatic tactic.</p>
</div>

### B. Against …Nc6 before …c5

A knight on c6 blocks the c-pawn. White often has time to play c4 and develop the other knight actively. If Black later wants …c5, the knight must move or a structural change must make the advance possible.

Game 14 follows `1.d4 d5 2.Bf4 Nc6 3.e3 Nf6 4.c4 dxc4 5.Bxc4 e6 6.Nc3 Bd6 7.Bg3 Bxg3 8.hxg3`.

<div>
  <img src="assets/london-system/diagram-06-nc6-hfile.svg" alt="An early ...Nc6 and a half-open h-file — source game 14, ply 15, White-oriented board" width="480"/>
  <p><strong>An early ...Nc6 and a half-open h-file.</strong> After 8.hxg3: White has a half-open h-file, with Black’s h7-pawn still on it. The doubled g-pawns are a cost; keeping e3 preserves support for d4.</p>
</div>

White has a half-open h-file and sensible development; Black’s h7-pawn remains a potential target. That is compensation for exchanging the bishop, not a guaranteed attack. Black can castle, pressure the centre and contest files. The follow-up must involve the rest of White's army.

### C. Against a quiet …d6 setup

When Black does not contest d4 promptly, c4 gives more space and supports an active Nc3. In game 7, Aman uses h3, c4, Nc3 and Be2. The bishop choice anticipates a future …e5-e4 advance. [His explanation starts near the beginning of Part 2.](https://www.youtube.com/watch?v=pkOkSGuQvh8&t=51s)

<div>
  <img src="assets/london-system/diagram-03-space-c4.svg" alt="Quiet black centre: take more space — source game 7, ply 15, White-oriented board" width="480"/>
  <p><strong>Quiet black centre: take more space.</strong> After 8.Be2: c4 and Nc3 use the space Black has conceded. Be2 avoids an ...e5-e4 tempo against Bd3.</p>
</div>

A useful question is: **what would c3 be protecting right now, and what would c4 let my pieces do?** If the answer to the first is “nothing urgent,” you may be able to take more space.

### c3 or c4 after castling?

In [game 56 against mhallexpantaran](https://www.chess.com/game/live/51157789599), Aman kept both options open through move seven.

`1.d4 Nf6 2.Bf4 d6 3.e3 g6 4.h3 Bg7 5.Nf3 O-O 6.Bh2 Re8 7.Be2 Nbd7`

At [15:53 in Part 9](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=953s), Aman explains why he’s waiting to move the c-pawn. With the rook on e8 and knight on d7 both supporting …e5, he expected that push and played **8.c4**. Black replied **8…c5** and Aman castled on move nine. [Looking back at 24:47](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1487s), he says he probably pushed the c-pawn a move too soon.

**Try 8.O-O first.** You get your king to safety and give Black a chance to show which pawn will attack d4. [Aman compares these two positions at 25:10](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1510s).

| **After 8…e5** | **After 8…c5** |
| :---: | :---: |
| <img src="assets/london-system/compare-c-pawn-e5.svg" width="390" alt="Analysis of game 56 after 8.O-O e5. White can play c4 and leave c3 for the knight."/> | <img src="assets/london-system/compare-c-pawn-c5.svg" width="390" alt="Analysis of game 56 after 8.O-O c5. White can play c3 to support d4."/> |
| **9.c4** takes space and leaves c3 for the knight. After Nc3, both the pawn and the knight control d5. [Watch at 25:48](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1548s) | **9.c3** backs up d4. With Black’s e-pawn still on e7, you can prepare e4 and aim for e5. If Black takes on d4, you can recapture with either pawn. [Watch at 25:58](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1558s) |

**What does c3 give you after …c5?** Try both moves on the right-hand board. With **9.c4** you’re back in the game against mhallexpantaran. Play **9.c3** instead and you’ve reached the position Aman had against [ThAnt82 in game 46](https://www.chess.com/game/live/51048035907). He’d played c3 on move six and castled on move nine. After **9…cxd4**, **10.cxd4** would keep the e-pawn free to advance. Aman chose **10.exd4**, keeping the c-pawn on c3 to defend d4.

Compare [game 42 against clevs1103 (Part 7, 6:17)](https://www.youtube.com/watch?v=-guvn4tkgmU&t=377s). Black had already played **…d5** and followed up with **…c5**. Aman played **6.c3** and later put his knight on e5 with **14.Ne5**.

#### Where will your play come from?

Before you play **c3**, look at **e5**. Can you put a knight there and support it with f4? If the knight can’t stay there, could you push your e-pawn to e4 and eventually e5? If neither plan looks promising, consider **c4**. You gain space on the queenside and leave c3 free for your knight.

| Black’s setup | White’s plan | Why it works |
| --- | --- | --- |
| [**…d5 and …c5** · Chapter 24](https://lichess.org/study/uaNjetG3/qVMhS0QK) | **c3, then Ne5 and f4 for a kingside attack** | Black’s d-pawn has gone past d6, so it can’t chase a knight off e5. Aman’s bishop has already moved to g3. Once the knight leaves f3, the f-pawn is free to advance. |
| [**…d6 and …e5** · Chapter 57](https://lichess.org/study/uaNjetG3/78Vre5MX) | **c4, Nc3** | Black occupies e5 and defends it with the d6-pawn. The c4-pawn and the knight on c3 can fight for d5 instead. |
| [**…d6 and …c5** · Chapter 58](https://lichess.org/study/uaNjetG3/190GH1Y9) | **c3, then prepare e4–e5** | Black’s e-pawn is still on e7. With c3 supporting d4, you can prepare e4. Black’s d6-pawn still guards e5, but trading pawns there can open lines for your pieces. |

Watch [Aman play 9.Ne5 and 10.f4 against Gionabaldo2 (Part 17, 2:29)](https://www.youtube.com/watch?v=qm5t3xAdJMk&t=149s). In Part 9, Aman [says c3 is playable against …e5 (25:19)](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1519s), then [explains why he misses the Ne5 and f4 plan (25:34)](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1534s). Pushing the a- and b-pawns feels slow to him. With c4 and Nc3, White can put pressure on the centre straight away.

## 5. …Qb6: identify which position you actually have

There are several different queen-pressure problems in this series. Do not combine them into one memorized trick.

### A. c3 has already been played: Qb3 and the half-open a-file

In game 22, `1.d4 d5 2.Bf4 c5 3.e3 Nc6 4.c3 Qb6 5.Qb3` answers pressure with pressure. The game continues `5…Nf6 6.Nd2 Bf5 7.dxc5 Qxb3 8.axb3`.

<div>
  <img src="assets/london-system/diagram-08-qside-queens.svg" alt="Let Black make the queen exchange — source game 22, ply 15, White-oriented board" width="480"/>
  <p><strong>Let Black make the queen exchange.</strong> After 8.axb3: doubled b-pawns come with a half-open a-file; Black’s a7-pawn remains. Compare activity with structure before condemning the recapture.</p>
</div>

White accepts doubled b-pawns because the a-file becomes half-open for White and the queens are gone; Black’s a7-pawn remains on the file. In this exact position, capturing on c5 first also changes the material and central tension. White still needs development; the structural imbalance does not win by itself.

Game 34 gives a more ambitious follow-up after a similar queen exchange: b4 supports the advanced c5-pawn and prepares more queenside space.

<div>
  <img src="assets/london-system/diagram-09-qside-break.svg" alt="Use b4 after the queen exchange — source game 34, ply 17, White-oriented board" width="480"/>
  <p><strong>Use b4 after the queen exchange.</strong> After 9.b4: the b-pawn supports the advanced c5-pawn and threatens to gain more queenside space. Black can still counter in the centre.</p>
</div>

Learn what the recapture gives you. Do not conclude that doubled b-pawns are always desirable or that the queens should never be exchanged by White. The best move can change with one pawn or knight placement.

### B. A sharp symmetric exception: Nb5 is not automatic

Game 31 is a warning against learning only from the result:

`1.d4 d5 2.Bf4 Bf5 3.c4 e6 4.Nc3 Nf6 5.e3 c5 6.Qb3 Qb6 7.cxd5 exd5 8.Nb5?`

White eventually won, but **8…c4!** is a strong reply. It attacks Qb3 while the knight's apparent threat on d6 creates a tactical distraction. One checked illustration is `9.Nd6+ Qxd6 10.Bxd6 cxb3 11.Bxf8 Rxf8 12.axb3`; Black has won a piece for a pawn. This is editorial analysis, not the played line.

Stockfish prefers `8.Qxb6` in the position before Nb5. The deeper check after Nb5 strongly favors Black. The game's `8…Na6` also allowed Black good play; the subsequent win does not establish the knight jump's soundness. See the [validation report](../sources/london-system-validation.md) for search settings and scores.

### C. …Qb6 before c3: the bishop and b2 can both become problems

Game 19 reaches `1.d4 Nf6 2.Bf4 c6 3.e3 Qb6`. Aman plays Qc1, but `…Nh5` then forces a decision about the bishop. In the game he exchanges it for the b8-knight.

<div>
  <img src="assets/london-system/diagram-10-early-qb6.svg" alt="An early ...Qb6 changes the priorities — source game 19, ply 6, White-oriented board" width="480"/>
  <p><strong>An early ...Qb6 changes the priorities.</strong> After 3...Qb6: b2 is attacked before White has played c3. Qc1 is the played defense, but ...Nh5 then forces a bishop decision.</p>
</div>

The point is not “always defend b2 with Qc1.” The queen defense may leave a concession elsewhere. Aman explicitly reviews this awkward move order in [Part 4](https://www.youtube.com/watch?v=rwsumP3aq_I&t=985s). When Black pressures b2 early, check whether your normal development plan still protects the bishop and the centre.

### D. The …Qxb2 gambit: concrete play and a result that cuts both ways

Games 112 and 123 share:

`1.d4 Nf6 2.Bf4 c5 3.e3 Qb6 4.Nc3 Qxb2 5.Nb5 Nd5 6.Rb1 Qxa2 7.Ra1 Qb2 8.Rb1`

<div>
  <img src="assets/london-system/diagram-18-poisoned-pawn.svg" alt="The sharp ...Qxb2 line — source game 112, ply 8, White-oriented board" width="480"/>
  <p><strong>The sharp ...Qxb2 line.</strong> After 4...Qxb2: White plays Nb5 and Rb1 to gain time against the queen. This is a concrete gambit, not a free attack.</p>
</div>

White gains tempi against the queen and threatens jumps with the knight. This is a gambit. White has given up real pawns, and Black's best defense matters. In game 112 Black blunders `8…Qc3+?`, allowing Nxc3 and a winning material imbalance. That is an example of punishing a mistake, not a refutation of …Qxb2.

In game 123 Black instead plays `8…Qa2`. Aman chooses c4 and eventually loses. The engine prefers **9.Ra1**, retaining the queen-chase possibility, to the game's immediate **9.c4**. At the tested search limits c4 gives Black the better game; a strong answer is `9…Qa5+`, while the game's `9…Nxf4` still allows White to return to a repetition idea with Ra1.

<div>
  <img src="assets/london-system/diagram-19-gambit-warning.svg" alt="The same gambit against stronger defense — source game 123, ply 16, White-oriented board" width="480"/>
  <p><strong>The same gambit against stronger defense.</strong> After 8...Qa2: Ra1 keeps the queen-chase resource, while the played c4 gives Black a stronger reply. Ra1 does not force Black to repeat.</p>
</div>

The [finale discussion](https://www.youtube.com/watch?v=Zkcyyj9xTT8&t=670s) acknowledges the repetition motif. For example, `9.Ra1 Qb2 10.Rb1 Qa2` reaches a third occurrence of the position after 6…Qxa2 when the complete game history is counted. Black can deviate, so this resource is **not a forced draw**. Repeating a position is a legitimate outcome. If you want a lower-maintenance repertoire, study the concrete defense of b2 rather than adopting a pawn gambit from its most spectacular win.

## 6. A recapture is a structural decision

### Leave the bishop on f4 or play Bg3?

**Look at Black’s queenside knight.** White’s pieces were on exactly the same squares after `6…Bd6` in both games. Against mblaoc, Black had spent a move on `…a6` and the knight was still on b8. Aman left his bishop on f4. Against Gionabaldo2, the knight was already on c6 and Aman played his usual `Bg3`.

| [Game 25 vs mblaoc](https://www.chess.com/game/live/50880602409) · **7.Bd3** | [Game 117 vs Gionabaldo2](https://www.chess.com/game/live/54499831195) · **7.Bg3** |
| :---: | :---: |
| <img src="assets/london-system/compare-bd3.svg" width="390" alt="After 7.Bd3, Black’s knight is on b8. White is ready to meet Bxf4 with exf4."/> | <img src="assets/london-system/compare-bg3.svg" width="390" alt="After 7.Bg3, Black’s knight is on c6. White is ready to meet Bxg3 with hxg3."/> |
| **Leave the bishop on f4.** After `7…Bxf4 8.exf4`, the pawns on d4 and f4 both control e5. White can put a rook on the half-open e-file. | **Retreat to g3.** After `7…Bxg3 8.hxg3`, the rook on h1 looks straight at h7. The pawn on e3 still helps defend d4. |
| [Part 5, 1:50 · Why he allows the trade](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=110s) · [2:11 · The e-file or e4](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=131s) | [Part 17, 1:40 · Watch Bg3](https://www.youtube.com/watch?v=qm5t3xAdJMk&t=100s) · [1:55 · The main line](https://www.youtube.com/watch?v=qm5t3xAdJMk&t=115s) · [Part 6, 1:43 · The h-file](https://www.youtube.com/watch?v=PqFwbmSvm38&t=103s) |

The green arrows show how White **would** recapture. Neither opponent took the bishop. On the left, play continued `7…c4 8.Bc2 b5 9.Bxd6 Qxd6 10.e4`. On the right, Black castled and Aman developed his other bishop with `8.Bd3`.

**Can you play Bd3 now and decide about Bg3 later?** Yes. In [Part 11, 1:30–1:59](https://www.youtube.com/watch?v=vyxK0vqxowo&t=90s), Aman has already played Bd3. He explains that if Black plays `…Nc6`, he’ll be back in his usual main line and will retreat to g3. Two games reached exactly the same position after `7.c3`.

- Against [costalseas](https://www.chess.com/game/live/52076442787), Black played `7…Qc7`. Aman traded bishops, put his knight on e5 and supported it with the f-pawn. Play continued `8.Bxd6 Qxd6 9.Ne5 Nbd7 10.f4`.
- Against [zatonoichi](https://www.chess.com/game/live/52186865013), Black played `7…Nc6`. Aman replied `8.Bg3`, just as he’d described. [Watch Part 13 at 53:05](https://www.youtube.com/watch?v=izNk3Dd4zZA&t=3185s).

**A way to remember the difference** is to count the attacks on d4. On c6 the knight joins the c5-pawn in attacking d4. If you play Bg3 and recapture with the h-pawn, both c3 and e3 still defend d4. Aman played `7.Bg3` in all three games where he faced the setup on the right (117, 118 and 125).

**What if Black takes on g3?** In [game 38 against ramnath246](https://www.chess.com/game/live/50986784559), Aman played `7.Bg3 Bxg3 8.hxg3`. Even after the queens came off with `11…Qxd1+ 12.Rxd1`, White could still attack down the h-file. [Watch from Part 6, 54:30](https://www.youtube.com/watch?v=PqFwbmSvm38&t=3270s) as Aman takes on h7 with check, brings the other rook to h1 and wins with `26.Rh8+`.

### What changes when you play c4?

In both diagrams the pawn on c3 can still defend d4 after exf4. What if you’ve played c4 and exchanged that pawn? [Aman explains the difference in Part 7 at 1:00](https://www.youtube.com/watch?v=-guvn4tkgmU&t=60s).

| Exchange | What the recapture can give White | What to check |
| --- | --- | --- |
| `…Bxf4 exf4` with c3 and d4 intact | The c3/d4/f4 pawns control important central squares; e5 becomes a useful outpost. | The e-file becomes half-open for White if Black retains an e-pawn; e3 is vacated, and f4 may become a target. |
| `…Bxf4 exf4` after c4 | Central activity and a half-open e-file may still matter. | If the c-pawn has been exchanged, moving e3 to f4 can leave the d4-pawn isolated. The doubled f-pawns may also become targets. |
| `…Bxg3 hxg3` | A half-open h-file while Black retains an h-pawn, plus a pawn on g3 that controls f4/h4. | The often-doubled g-pawns, king placement and whether the rook can use the file; retaining e3 can help support d4. |
| `…cxd4 exd4` | c3 continues to support d4; the e-file becomes half-open for White if Black retains an e-pawn. | Tactics on e3/e4, a backward pawn, or a piece on the file can change the choice. |
| `…cxd4 cxd4` | Both c-pawns have left their file, opening the c-file and changing the centre. | You have removed c3's support and altered the knight's routes; compare the resulting position. |

For a concrete comparison, in game 14’s position after 6…Bd6, the illustrative line `7.Nf3 Bxf4 8.exf4` leaves d4 isolated: White’s c-pawn has gone and the e-pawn has moved to f4. The game’s Bg3 and hxg3 keep the e3-pawn supporting d4, at the cost of doubled g-pawns.

## 7. Preserve the bishop when it is worth preserving

### When should you play h3?

Before you play Nf3, ask **“If Black plays …Nh5, where will my bishop go?”** If Be5 is safe, you can usually carry on developing. If Black controls e5 or is about to play …d6, consider h3 while you have time. From h2 the bishop still looks down the same diagonal towards b8.

**Playing h3 and playing Bh2 are two separate decisions.** Across the 130 games, Aman played h3 by move six in [22 games](../sources/london-system.md#early-h3-in-the-game-scores). Black’s d-pawn was still on d7 in 12 of those games and on d6 in the other ten. In five of the 22 games, Aman never played Bh2.

- [Compare …d5 and …d6](#can-the-bishop-go-to-e5) to see when Be5 works.
- [Compare two Dutch Defences](#why-play-h3-against-the-dutch) to see why Aman makes room even before …d6.
- [See why …g6 changes the tactics](#what-does-g6-change) even when the queen can still reach h5.
- [Decide when to use h2](#when-should-the-bishop-actually-move) and when to deal with the centre first.

#### Can the bishop go to e5?

In [Part 1 at 10:41](https://www.youtube.com/watch?v=3bULUDwHYtc&t=641s), Aman explains why he looks at Black’s d-pawn before spending a move on h3. [At 11:37](https://www.youtube.com/watch?v=3bULUDwHYtc&t=697s) he sums up when to make room on h2.

It’s White’s fourth move in both games. Only the black d-pawn is on a different square. The green arrows show what Aman played next.

| **…d5 leaves e5 available** · [Game 57 vs fedebaredes](https://www.chess.com/game/live/51158404931) | **…d6 controls e5** · [Game 7 vs Eddiedj](https://www.chess.com/game/live/50363951779) |
| :---: | :---: |
| <img src="assets/london-system/compare-h3-d5.svg" width="390" alt="Black’s pawn is on d5. White plays 4.Nd2 and can later move the bishop from f4 to e5."/> | <img src="assets/london-system/compare-h3-d6.svg" width="390" alt="Black’s pawn on d6 attacks e5. White plays 4.h3 to make room for the bishop on h2."/> |
| **4.Nd2.** Aman develops a knight. He meets `4…Bd6 5.Ngf3 Nh5` with `6.Be5`. After `6…Bxe5 7.Nxe5`, the knight has cleared f3 and White’s queen attacks h5. | **4.h3.** Now `Be5` would lose the bishop to `…dxe5`. Aman frees h2 before playing Nf3. He can now meet `…Nh5` with `Bh2`. In the game he plays `9.Bh2` just before `9…e5`. |
| [Part 9, 26:26 · Why Be5 works](https://www.youtube.com/watch?v=rfbOu4mA-hQ&t=1586s) | [Part 2, 0:51 · Playing h3 early](https://www.youtube.com/watch?v=pkOkSGuQvh8&t=51s) |

**Why play h3 before Nf3?** After either move shown in green, `4…Nh5?` loses a knight to `5.Qxh5`. [At 10:26 in Part 1](https://www.youtube.com/watch?v=3bULUDwHYtc&t=626s), Aman points out that a knight on f3 blocks the queen’s path from d1 to h5. [Game 60 shows what happens when Black forgets this.](#2-the-pieces-have-jobs-and-the-order-matters)

Try `4.Nf3 Nh5` in the position on the right. If you play `5.Be5?`, Black can take your bishop with `5…dxe5`. Now try Aman’s move order, `4.h3 Bd7 5.Nf3`. If Black plays `5…Nh5`, you have `6.Bh2`. In the game Black chose `5…Bc6` instead.

#### Why play h3 against the Dutch?

[Against blacklisted8](https://www.chess.com/game/live/50981434911), Aman played `1.d4 f5 2.Bf4 Nf6 3.e3 b6 4.h3`. **If the queen can already take a knight on h5, why play h3?**

Look one move ahead. Aman wants to play **Nf3**, which will block his own queen. By moving the h-pawn first he gives the bishop a way out before the knight goes to f3. [At 19:02 in Part 6](https://www.youtube.com/watch?v=PqFwbmSvm38&t=1142s), he explains why he likes having that choice against the Dutch.

| **Game 35 · After 4.h3** | **Same game · After 4…Bb7 5.Nf3** | **[Game 62 · …g6 instead of …b6](https://www.chess.com/game/live/52000182985)** |
| :---: | :---: | :---: |
| <img src="assets/london-system/compare-h3-dutch-b6.svg" width="265" alt="After 4.h3 against blacklisted8 the queen still sees h5 through e2, f3 and g4."/> | <img src="assets/london-system/compare-h3-dutch-nf3.svg" width="265" alt="After 4…Bb7 5.Nf3 the knight blocks the queen. If Black plays Nh5, White can retreat to h2."/> | <img src="assets/london-system/compare-h3-dutch-g6.svg" width="265" alt="After 4.h3 against Ahirsa1953 the g6-pawn protects h5. The bishop can retreat to h2."/> |
| **The queen can take.** Try `4…Nh5? 5.Qxh5+`. White wins the knight with check because Black’s f-pawn has left f7. | **The queen is blocked.** If Black plays `5…Nh5`, the knight attacks both f4 and g3. The bishop can go all the way to h2 with **6.Bh2**. | **The queen can reach h5, but Black can take her.** After `4…Nh5 5.Qxh5? gxh5`, White has given up a queen for a knight. Instead, **5.Bh2** keeps the bishop. |
| [Part 6, 18:51 · The opening](https://www.youtube.com/watch?v=PqFwbmSvm38&t=1131s) | [19:02 · Why keep h2 free?](https://www.youtube.com/watch?v=PqFwbmSvm38&t=1142s) | [Part 10, 12:19 · The other Dutch setup](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=739s) |

**Could Aman have waited?** Yes. In game 35, `4.Nf3 Bb7 5.h3` reaches the middle diagram too. Even `4.Nf3 Nh5` allows `5.Be5` because Black hasn’t played …d6. Aman prefers to make room while d4 is safe. That way, even if Black later plays …d6 and takes e5 away, the bishop still has h2.

The …Nh5 lines above are examples. In the middle diagram Black played **5…e6**. Aman developed with Be2, c4 and Nc3 and never played Bh2. In game 62 Black played **4…Bg7** and Aman waited until move 13 to retreat.

**What about …b6 without …f5?** In [game 93](https://www.chess.com/game/live/53734794643), Aman played `1.d4 b6 2.Bf4 Bb7 3.e3 Nf6 4.h3 d6 5.Nf3 Nbd7 6.Bh2`. [Listen at 50:36 in Part 14](https://www.youtube.com/watch?v=3PohHinhSHY&t=3036s). He expects …e5. With the bishop already on h2, that push won’t attack it.

**Can you play h3 after Nf3?** Against [ellwright](https://www.chess.com/game/live/50881257961), Black had played `…b5`, `…Bb7` and `…a6`. White’s knight was already on f3 and Black could still play `…d6`. Aman played [5.h3 in Part 5 at 12:53](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=773s) and [pointed out the retreat at 13:20](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=800s). Black eventually played `9…d6`. [At 13:34](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=814s), Aman wonders whether he’s moving the bishop a little early with `11.Bh2`. Black replied `11…e5`.

#### What does …g6 change?

A kingside fianchetto means Black plays …g6 and develops the bishop to g7. **It’s the pawn on g6 that protects h5.** If Black plays …Nh5, the knight attacks your bishop on f4 and also covers g3. Moving the h-pawn frees h2 so your bishop can retreat past g3. It doesn’t stop …Nh5.

Here Black actually played …Nh5 in both games. White’s queen has a clear path to h5 in each diagram. Would you take the knight?

| **[Game 1 · The h-pawn is still on h2](https://www.chess.com/game/live/50356815043)** | **[Game 30 · The h-pawn has gone to h4](https://www.chess.com/game/live/50886017747)** |
| :---: | :---: |
| <img src="assets/london-system/compare-h3-nh5-bg5.svg" width="390" alt="After 4.c3 Nh5 Black’s g6-pawn defends the knight. With h2 occupied, White plays 5.Bg5."/> | <img src="assets/london-system/compare-h3-nh5-bh2.svg" width="390" alt="After 5.h4 Nh5 Black’s g6-pawn defends the knight. White has freed h2 and plays 6.Bh2."/> |
| After `4.c3 Nh5`, Aman plays **5.Bg5**, attacking e7. Taking the knight would lose the queen to …gxh5. | After `5.h4 Nh5`, Aman plays **6.Bh2**. Advancing two squares freed h2 just as h3 would have, and now he can attack g6 with h5 once the knight moves. |
| [Part 1, 1:18 · The threat](https://www.youtube.com/watch?v=3bULUDwHYtc&t=78s) · [1:36 · Bg5](https://www.youtube.com/watch?v=3bULUDwHYtc&t=96s) | [Part 5, 50:18 · Bh2](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=3018s) |

So …g6 tells you to **check whether Qxh5 is safe**. Your choice of h3, h4 or another developing move depends on what you want to do in the centre and where your bishop can go.

#### When should the bishop actually move?

In both games below Aman started with `1.d4 Nf6 2.Bf4 g6 3.e3 Bg7 4.h3`. By move seven Black has chosen a different centre in each game. **Which position gives you time for Bh2?**

| **[Game 42 · …d5 and …c5](https://www.chess.com/game/live/51045627839)** | **[Game 46 · …d6 and …Nbd7](https://www.chess.com/game/live/51048035907)** |
| :---: | :---: |
| <img src="assets/london-system/compare-h3-centre.svg" width="390" alt="After 4…d5 5.Nf3 c5 6.c3 cxd4 Aman recaptures on d4 and leaves the bishop on f4."/> | <img src="assets/london-system/compare-h3-retreat.svg" width="390" alt="After 4…O-O 5.Nf3 d6 6.c3 Nbd7 Aman retreats to h2 before Black plays e5."/> |
| `4…d5 5.Nf3 c5 6.c3 cxd4`. **7.exd4** takes the pawn back. With Black’s d-pawn on d5, Be5 is still an option. Aman kept the bishop on f4 while he developed with Bd3 and castled. | `4…O-O 5.Nf3 d6 6.c3 Nbd7`. Black is preparing …e5. **7.Bh2** gets out of the way while d4 is safe. Aman then puts his other bishop on e2 so …e4 won’t attack a bishop on d3 as well as the knight on f3. |
| [Part 7, 6:09 · An early h3](https://www.youtube.com/watch?v=-guvn4tkgmU&t=369s) | [Part 7, 29:10 · h3](https://www.youtube.com/watch?v=-guvn4tkgmU&t=1750s) · [29:22 · Bh2 and Be2](https://www.youtube.com/watch?v=-guvn4tkgmU&t=1762s) |

**Sometimes you need h2 on the very next move.** Look at the pawn attacking f4 in each position.

| **[Game 89 · …e5](https://www.chess.com/game/live/53732416629)** | **[Game 18 · …g5](https://www.chess.com/game/live/50810940367)** |
| :---: | :---: |
| <img src="assets/london-system/compare-h3-e5.svg" width="390" alt="Black has just played 4…e5, attacking f4. White plays 5.Bh2."/> | <img src="assets/london-system/compare-h3-g5.svg" width="390" alt="Black’s pawn on h4 covers g3. After 6…g5 the bishop can retreat from f4 to h2."/> |
| After `3…Nbd7 4.h3 e5`, **5.Bh2** keeps the bishop on the diagonal and leaves the pawn on d4 attacking e5. Aman reached this same position two games earlier against geovin. | Black’s h-pawn has reached h4, so **Bg3** would lose the bishop to …hxg3. Aman played `6.h3 g5 7.Bh2`. The bishop can pass through g3 even though it can’t safely stop there. |
| [Part 14, 12:54 · Aman recognises the position](https://www.youtube.com/watch?v=3PohHinhSHY&t=774s) | [Part 4, 1:36 · Aman spots the threat](https://www.youtube.com/watch?v=rwsumP3aq_I&t=96s) |

**When can h3 wait?** If Black has already played …d5 and …g6, compare [Aman’s plan with Nc3 and h4](#why-play-nc3-against-g6). Against …d6 and …g6 he also plays [Nc3 and e4](#10-d6-and-g6-the-e4-centre-and-queenside-castling). Check what you can do in the centre before spending a move on the bishop.

### Making room for the bishop

In [game 6 at 42:31 in Part 1](https://www.youtube.com/watch?v=3bULUDwHYtc&t=2551s), Aman plays `4.h3 e5 5.Bh2`. In [game 11 at 24:47 in Part 2](https://www.youtube.com/watch?v=pkOkSGuQvh8&t=1487s), he explains why he moves the bishop to h2 before Black can attack it.

<div>
  <img src="assets/london-system/diagram-04-bishop-shelter.svg" alt="Prepare a home for the bishop — source game 11, ply 14, White-oriented board" width="480"/>
  <p><strong>Prepare a home for the bishop.</strong> After 7...Na6: White has already used h3 and Bh2 to shelter the bishop before Black can advance ...e5 with tempo.</p>
</div>

If you’re considering Be5, check whether Black can chase the bishop again with …f6 or a knight. [Bg3 can also work](#leave-the-bishop-on-f4-or-play-bg3), especially when …Bxg3 would give your rook the h-file.

Aman's preference for keeping the London bishop is practical: it can remain active on the h2-b8 diagonal and support attacks. It is not an obligation. If an exchange gives you useful central control, removes a key defender or develops another piece, compare it honestly.

<div>
  <img src="assets/london-system/diagram-22-bishop-exchange.svg" alt="Let the bishop go when a piece improves — source game 130, ply 18, White-oriented board" width="480"/>
  <p><strong>Let the bishop go when a piece improves.</strong> After 9...h6: the exchange on f4 has improved White's remaining knight. There is no duty to preserve the London bishop at any cost.</p>
</div>

In the finale game, `7…Nd5 8.Ne2 Nxf4 9.Nxf4` trades the bishop for a central knight and improves White's other knight. The rest of the game becomes an active positional struggle. The opening's name does not require the original bishop to survive.

## 8. Pawn breaks turn development into play

### e4: challenge Black's centre

The common preparation is Nd2, Bd3 and sometimes Qe2 or Re1. Count attacks on e4 and calculate …dxe4 before pushing. If Black has advanced …c4, d4 is no longer under attack from the c-pawn; White may have more freedom to challenge d5 with e4.

<div>
  <img src="assets/london-system/diagram-12-central-break.svg" alt="Answer ...c4 by looking at e4 — source game 129, ply 15, White-oriented board" width="480"/>
  <p><strong>Answer ...c4 by looking at e4.</strong> After 8.e4: Black pushed past d4 with ...c4; White uses the time and Nd2 support to challenge the centre.</p>
</div>

Game 129 gives a clear example: `1.d4 Nf6 2.Bf4 d5 3.e3 c5 4.c3 Nc6 5.Nd2 Qb6 6.Qb3 c4 7.Qc2 g6 8.e4`. The queen steps out of the c-pawn's attack and supports the central break. Black's queenside space does not mean White must sit still.

Do not play e4 just because a book diagram shows it. If it leaves d4 loose, opens the king or allows a tactical capture, first improve the position. Aman's occasional premature or inaccurate breaks remain part of the record; the engine audit does not conceal them.

### Ne5 and f4: establish a central piece, then support it

A knight on e5 can obstruct Black, threaten checks and make a rook lift possible. f4 can support that knight and increase attacking space. It also weakens squares around the king and commits another pawn. Check whether …f6 can drive the knight away and whether you can meet a central break.

The [Part 17 main-line explanation](https://www.youtube.com/watch?v=qm5t3xAdJMk&t=115s) develops these ideas together. The sequence is useful because the pieces cooperate, not because f4 carries a built-in attack.

### e5: restrict the defender or gain a tempo

Once White has an e4-centre, e5 can attack Nf6 and clear lines for the bishops. It may also leave d5 or d4 weak. Calculate captures and the next knight square. Against a well-developed opponent, a premature advance can hand over the central squares you meant to control.

## 9. …d5 and …g6: Nc3 and a different kingside plan

Aman reaches the same position twice with `1.d4 d5 2.Bf4 Nf6 3.e3 g6 4.Nc3 Bg7 5.h4`. He wants to play h5 if Black castles. What if Black stops h5? Look at the other side of the board.

<div>
  <img src="assets/london-system/diagram-15-grunfeld-setup.svg" alt="Against ...d5 and ...g6: Nc3 and h4 — source game 59, ply 9, White-oriented board" width="480"/>
  <p><strong>Against ...d5 and ...g6: Nc3 and h4.</strong> After 5.h4: White supports a kingside expansion. If Black stops h5 with ...h5, change plans rather than push automatically.</p>
</div>

Would you rather see Black play …c6 or …Nc6? Look at who controls b5 after each move.

- **The pawn goes to c6.** Against [jrmalcovich2017](https://www.chess.com/game/live/50886017747), play continued `5…Nh5 6.Bh2 c6`. The pawn covers b5. Aman carried on with his kingside attack. [Watch Aman plan h5 in Part 5 at 50:08](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=3008s) and play `7.Be2 Nf6 8.h5`.
- **The knight goes to c6.** In game 59, Black stopped h5 with `5…h5`. After `6.Nf3 Nc6`, the knight blocks its own c-pawn. That gives Aman time to play Nb5.

### Why play Nc3 against …g6?

[In Part 17 at 45:42](https://www.youtube.com/watch?v=qm5t3xAdJMk&t=2742s), Aman says he prefers Nc3 to the usual c3 setup against a fianchetto. To see what the knight can do, **follow the bishop’s diagonal from f4 through e5 and d6 to c7**. In which position can you attack c7 twice?

| **…d5 leaves the diagonal open** · [Game 59 vs hsingh69](https://www.chess.com/game/live/51996105431) | **…d6 blocks the diagonal** · [Game 63 vs Azarnina](https://www.chess.com/game/live/52000814175) |
| :---: | :---: |
| <img src="assets/london-system/compare-nc3-d5.svg" width="390" alt="After 6…Nc6, the bishop on f4 attacks c7. White plays 7.Nb5 to attack it twice."/> | <img src="assets/london-system/compare-nc3-d6.svg" width="390" alt="After 3…Bg7, the d6-pawn blocks the bishop’s path to c7. White plays 4.e4 with the knight on c3 defending the pawn."/> |
| **7.Nb5** brings a second attacker to c7. Black’s d-pawn controls e4, but it has left the bishop’s diagonal open. White threatens `Nxc7+`, forking king and rook. If the queen takes the knight, the bishop takes the queen. | **4.e4** puts a second pawn in the centre. Black’s d-pawn blocks the bishop’s path to c7, but it leaves e4 free. After `4…Nf6` the knight on c3 already defends e4, so Aman can play `5.Qd2`. |
| [Part 10, 1:32 · Why now?](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=92s) · [2:17 · Why Nc3 and Nb5 work so well together](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=137s) | [Part 10, 23:40 · Watch Nc3 and e4](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=1420s) · [24:04 · Aman’s plan to castle long](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=1444s) |

### When should you play Nb5?

Start from [game 59](https://www.chess.com/game/live/51996105431) after `1.d4 d5 2.Bf4 Nf6 3.e3 g6 4.Nc3 Bg7 5.h4 h5`. Aman plays **6.Nf3** first. What does he gain by waiting one move?

Look at Black’s queenside in each diagram. **Can the knight get to a6 to defend c7? Can the c-pawn then chase your knight off b5?**

| **6.Nb5 straight away** · Analysis | **6.Nf3 Nc6 7.Nb5** · Game 59 | **6.Nf3 c5 7.Nb5** · Analysis |
| :---: | :---: | :---: |
| <img src="assets/london-system/compare-nb5-early.svg" width="265" alt="After 6.Nb5 the b8-knight can defend c7 from a6 and the c7-pawn can advance to c6."/> | <img src="assets/london-system/compare-nb5-nc6.svg" width="265" alt="After 6.Nf3 Nc6 7.Nb5 the knight on c6 blocks the c-pawn and cannot reach a6."/> | <img src="assets/london-system/compare-nb5-c5.svg" width="265" alt="After 6.Nf3 c5 7.Nb5 the b8-knight can still defend c7 from a6, but the pawn has passed c6."/> |
| **Black has both moves.** After `6…Na6 7.Nf3 c6 8.Nc3` your knight is back where it started. | **Neither move is available now.** The knight on c6 blocks its own pawn and can’t reach a6. You threaten `Nxc7+`. | **…Na6 still works.** Even with c7 empty, `Nc7+` would fork the king and rook. After `7…Na6` the fork is covered, but the pawn on c5 can’t go back to c6. |
| [Part 10, 1:47 · Why wait?](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=107s) | [1:35 · Black plays …Nc6](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=95s) | [1:32 · What if Black plays …c5?](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=92s) |

**What happened in the middle diagram?** Black could have castled to avoid the fork. After `7…O-O 8.Nxc7 Rb8 9.Nb5`, White has won a pawn. In the game, [Black played 7…e5](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=118s). That cut the bishop off from c7 and attacked it. After `8.Nxe5 Nxe5 9.Bxe5`, the bishop was aiming at c7 again. Now `9…c6` came too late. Aman played `10.Nc7+ Kf8 11.Nxa8`.

[Listen to Aman at 2:41 in Part 10](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=161s) as he tries to find a way out for the knight. Black eventually caught it with `16…Qxa8`. What did Aman gain? He traded a knight for a rook and picked up Black’s e-pawn along the way. He’s up the exchange and a pawn.

[At 6:49 in Part 10](https://www.youtube.com/watch?v=NtcXbhKBWwI&t=409s), Aman recommends Nc3 over c3 against …d5 and …g6. Before jumping to b5, check whether your bishop can still reach c7 and how Black can defend it.

**What would you play after …c5, Nb5 and …Na6?** Leave the knight on b5. If you insist on the fork, `8.Nc7+? Nxc7 9.Bxc7 Qxc7` costs you a piece. Instead, try `8.c3 O-O 9.a4`. The c-pawn helps defend d4. The a-pawn protects the knight, so you can develop the bishop on f1 without leaving b5 undefended.

Aman mentions Nb5 after …c5 [again in Part 17 at 46:10](https://www.youtube.com/watch?v=qm5t3xAdJMk&t=2770s). The line with 8.c3 and 9.a4 is our analysis. You can see him play the same two pawn moves in a different position below.

#### How Aman kept the knight on b5 against falk6464

In [game 126 against falk6464](https://www.chess.com/game/live/54511180359), Black’s c-pawn has already been exchanged on d4. Once again, Black can play …Na6 but has no …c6 to follow it up.

`1.d4 d5 2.Bf4 c5 3.e3 Qb6 4.Nc3 cxd4 5.exd4 Nf6 6.Nb5 Na6 7.c3 Bd7 8.a4`

| **Who’s defending b5?** | **Where can the knight go now?** |
| :---: | :---: |
| <img src="assets/london-system/compare-nb5-falk-a4.svg" width="390" alt="After 8.a4 the a-pawn and f1-bishop defend the b5-knight against the queen on b6 and bishop on d7."/> | <img src="assets/london-system/compare-nb5-falk-d6.svg" width="390" alt="After 10…Qd8 White can play Nd6 check, with the bishop on f4 protecting d6."/> |
| **7.c3** supports d4. After **7…Bd7**, Black’s bishop and queen both attack b5. The bishop on f1 needs help, so Aman plays **8.a4**. | After `8…e6 9.Nf3 Nh5`, the knight on h5 attacks the bishop on f4. Aman buys time with **10.a5**, attacking the queen. Black retreats with `10…Qd8`. **11.Nd6+ Bxd6 12.Bxd6** saves the bishop and covers f8, preventing Black from castling kingside. |
| [Part 18, 38:04 · The opening](https://www.youtube.com/watch?v=Zkcyyj9xTT8&t=2284s) · [38:26 · Supporting the knight](https://www.youtube.com/watch?v=Zkcyyj9xTT8&t=2306s) | [38:58 · Watch how Aman answers …Nh5](https://www.youtube.com/watch?v=Zkcyyj9xTT8&t=2338s) |

The threat on c7 drew Black’s knight to the edge of the board. Aman got more out of his own knight by keeping it on b5 until it could jump to **d6**.

## 10. …d6 and …g6: the e4 centre and queenside castling

Return to [the …d6 diagram](#why-play-nc3-against-g6). Here’s how Aman reaches it and prepares to castle in game 63.

`1.d4 d6 2.Bf4 g6 3.Nc3 Bg7 4.e4 Nf6 5.Qd2`

<div>
  <img src="assets/london-system/diagram-16-pirc-setup.svg" alt="Against ...d6 and ...g6: build the e4 centre — source game 63, ply 9, White-oriented board" width="480"/>
  <p><strong>Against ...d6 and ...g6: build the e4 centre.</strong> After 5.Qd2: Nc3 supports e4, while Qd2 prepares queenside castling and can back a later Bh6. Check Black’s central breaks and queenside counterplay first.</p>
</div>

In the game, Black played `5…h6` and Aman castled with `6.O-O-O`. If Black challenges your centre with …c5 or …e5, work out what happens to d4 and e4 before you start pushing pawns on the kingside.

### A loss worth studying

Game 114 against Victzzz begins with the same active knight development, but Black plays …c5, exchanges on d4 and then prepares …e5. After `10.Be3 e5 11.dxe5 dxe5 12.Bc4 Nd4`, Black has active central play.

<div>
  <img src="assets/london-system/diagram-17-central-counterplay.svg" alt="Fianchetto warning: do not surrender the centre — source game 114, ply 24, White-oriented board" width="480"/>
  <p><strong>Fianchetto warning: do not surrender the centre.</strong> After 12...Nd4: Bxd4 exd4 creates a protected d4-pawn, not a passed pawn: White’s c2-pawn remains on an adjacent file. A c3 challenge requires moving the c3-knight first.</p>
</div>

The game's `13.Bxd4 exd4` gives Black an advanced, protected d4-pawn. It is **not a passed pawn**: White’s c2-pawn remains ahead of it on an adjacent file. A c3 challenge requires moving the c3-knight first; the timing matters because Black can advance to d3. It is **not** an immediate losing blunder in the deeper engine comparison; White can defend. The eventual checkmate comes after further mistakes. Study how Black uses the centre and the dark squares, rather than attributing the loss to one bishop exchange or to Nc3 itself.

A useful alternative at the displayed position is Bd5, keeping central control. That is an engine-checked editorial candidate, not an assertion that Aman recommended it in the video.

## 11. Choose the queen and rook squares for the position

Qb3 is a pressure move; Qe2 connects pieces and supports e4; Qf3 can support the centre and reach h3; **Qb1** keeps the queen off the c-file and backs the Bd3 diagonal. If the bishop captures on e4 the queen can support it; direct queen pressure toward h7 requires the bishop to clear the line. A queen retreat can improve coordination.

<div>
  <img src="assets/london-system/diagram-11-q-b1.svg" alt="Qb1 keeps the queen off the c-file — source game 109, ply 19, White-oriented board" width="480"/>
  <p><strong>Qb1 keeps the queen off the c-file.</strong> After 10.Qb1: the queen backs the Bd3 diagonal and stays off the c-file. Bxe4 can be supported by the queen; direct queen pressure toward h7 requires the bishop to clear the line.</p>
</div>

Game 109 reaches Qb1 in a normal developed London. In the [Part 16 explanation](https://www.youtube.com/watch?v=klPQ8hPGCnU&t=1406s), Aman contrasts it with the more exposed Qc2 and also notes the possibility of b4. These are plans, not threats that must immediately win material.

Rook lifts such as Rf3-h3 are powerful when the centre is stable, the knight on e5 is secure and Black's pieces cannot attack the rook with gain of time. Before lifting, ask what you have stopped defending. A rook that joins an attack also leaves its old file.

An attack can succeed without mate. Extra pawns, a better ending or a weak opposing king can justify exchanging queens. Aman explicitly discusses an attack that produced three pawns and required a longer conversion in [Part 13](https://www.youtube.com/watch?v=izNk3Dd4zZA&t=1870s). Learn to recognize the gain you have earned and change tasks when the attack has done its work.

## 12. Two sacrifices with different lessons

### A. A Greek-gift win that was not forced

Game 39 reaches the familiar-looking Bxh7+ idea after Black castles. White has Bd3, Nf3 and a queen ready to join the attack.

<div>
  <img src="assets/london-system/diagram-13-greek-gift.svg" alt="Calculate before the Greek gift — source game 39, ply 16, White-oriented board" width="480"/>
  <p><strong>Calculate before the Greek gift.</strong> After 8...O-O: Bxh7+ is a candidate because Ng5+ and Qh5 can follow. Calculate both acceptance and refusal, not just the game result.</p>
</div>

Aman plays `9.Bxh7+ Kxh7 10.Ng5+ Kh8`, and Black resigns. White then has the forced mate `11.Qh5+ Kg8 12.Qh7#`. **10…Kg6!** is a checked defense, and the stronger search also finds **10…Kh6**. These forward king moves lead to roughly balanced play rather than a forced win for White. One illustrative continuation is `11.Qc2+ f5 12.O-O-O Qd6 13.Ndf3`; this requires further play and is not a forced mating sequence.

The deeper unrestricted search before the sacrifice prefers Qe2, keeping a useful advantage. The sacrifice gives up much of that advantage against accurate defense. The lesson is to calculate the king's **forward** escape as carefully as its retreat. Do not assume the usual picture proves the combination.

### B. A rook sacrifice from a loss that the engine supports

Game 66 builds an attack with Ne5, f4 and Rf3-h3. After `17…Nh5`, Aman plays `18.Rxh5 gxh5 19.Bxh7+ Kg7`.

<div>
  <img src="assets/london-system/diagram-14-rook-sacrifice.svg" alt="An attractive attack can still fail — source game 66, ply 34, White-oriented board" width="480"/>
  <p><strong>An attractive attack can still fail.</strong> After 17...Nh5: the played Rxh5 is a serious commitment. The game ended in a loss on time; the engine comparison separates the sacrifice from later play.</p>
</div>

Stockfish supports Rxh5 in this exact position. A deeper illustrative line continues **20.Qxh5**, while the actual game uses **20.Bd3** and later ends in a loss on time. The stronger review still favors White after Bd3; that move is not an immediate losing error. The engine's evaluation favors White after the rook sacrifice; it does not claim a forced mate. The lost game does not refute the combination.

Compare these examples together. A winning result can conceal a defensive resource; a losing result can contain a sound attack. The repertoire should preserve the teaching idea while recording the tactical qualification. Exact searches and legal analysis branches are in the [Stockfish report](../sources/london-system-validation.md) and companion study.

## 13. Two first moves that change the repertoire

### Against 1…e5: take, develop, and be willing to return the pawn

Aman usually takes the Englund pawn, develops Nc3, then looks for e4, f4 and Nf3 if Black recovers on e5. [Part 5 gives the practical plan.](https://www.youtube.com/watch?v=0hlDcA0Zc9M&t=2118s)

<div>
  <img src="assets/london-system/diagram-20-englund-boundary.svg" alt="An Englund sideline is not a London — source game 24, ply 7, White-oriented board" width="480"/>
  <p><strong>An Englund sideline is not a London.</strong> After 4.e4: White has returned the extra e5-pawn and developed with Nc3. Next f4 can gain time against Ne5.</p>
</div>

Game 24 starts `1.d4 e5 2.dxe5 Nc6 3.Nc3 Nxe5 4.e4`. White returns the extra pawn and builds the centre; a later f4 can gain a tempo against the e5-knight. The position remains tactical: ...Qh4, checks on b4 and pressure on f2 still need attention.

This is one response to the Englund, not a complete analysis of all Black's alternatives. If Black does not recover the pawn immediately, use the board in front of you. Do not apply the next moves mechanically.

### Against 1…c5: d5 takes useful space

<div>
  <img src="assets/london-system/diagram-21-benoni-boundary.svg" alt="Against 1...c5: take the space — source game 17, ply 3, White-oriented board" width="480"/>
  <p><strong>Against 1...c5: take the space.</strong> After 2.d5: the game has left the usual London. White can develop with e4, Nc3 and sometimes c4 rather than insist on Bf4.</p>
</div>

Game 17 begins `1.d4 c5 2.d5`. White can develop a Benoni-type centre with e4 and Nc3, often adding c4. The game is part of the speedrun's White repertoire but is not a standard London. Aman recommends this practical change rather than insisting on Bf4 against every first move.

## 14. A practical study route

1. **Learn the two central setups.** Replay game 25 for c3/Nd2 and game 7 for c4/Nc3. Explain the pawn choice before playing a move.
2. **Add bishop safety.** Study games 11 and 60 together: h3/Bh2 in one, the queen's h5 diagonal in the other. Recheck the line after Nf3.
3. **Learn exchanges, not just development.** Compare games 14, 22 and 130. Identify the file, square or piece that improves after each recapture.
4. **Study queen pressure with the exceptions attached.** Replay game 58, then the game 31 correction. Only then examine the sharp games 112 and 123.
5. **Add the active fianchetto branches.** Compare games 59 and 63, then the loss in game 114. Identify Black's central break before considering h-pawn moves.
6. **Calculate both sacrifices.** At the diagrams from games 39 and 66, write a defense for Black before opening the analysis. Include king escapes, exchanges and central counterplay.
7. **Practice conversion.** Select an extra-pawn ending from the full collection and play it against resistance. An opening advantage still needs a clock and a finish.

For a first pass, the 22 study chapters provide compact positions to replay or import into a chess study tool. Use the complete PGN when you want to understand how the middlegame actually unfolded. The game numbers agree across the guide, index, diagram manifest and engine record.

## 15. Your between-moves checklist

- What has Black changed in the centre: …c5, …c4, …e5, or an exchange on d4?
- Does my c-pawn belong on c3 or c4, and where does that put the b1-knight?
- Is my f4-bishop threatened, and is a retreat better than an exchange?
- Is the queen still watching h5, or has one of my own pieces blocked the line?
- What will be left after the next pawn exchange? Count the pawns and open files.
- Before a sacrifice, where can the king move forward, and what can Black exchange?
- If the attack wins material rather than mate, can I change to a simpler conversion?
