# bronze-ch7-1

Model: opus. Cost: $4.58. Turns: 71. Error: false (success).

I've written `films/bronze/src/ch7.py` (FILE 7, p92–p103, 23 shots) and `films/bronze/src/chend.py` (p104–p107, 7 shots ending on the end card). Both render, and every shot was checked on a 3-frame sheet. Only one stretch (9602, the bead and crown) got a full frame-by-frame sweep. No kit or neighbouring files were touched.

**Not yet at art-director standard:** the Troy shots (10501/10502). The houses read as plain boxes, the hill is simple and the smoke puffs are basic. The next step is `python3 still.py x.jpg --sweep 1601 1616 0.5`, then rework the Troy drawing (`chend_troy`).

**What the verdict shows:**
- Threads run as each is named, a verdigris haze breathes round every pin, and count slips (2 OF 6, 2 OF 6, 1 OF 6, NEEDS A PUSH) land under the cards. Troy gets an empty pencil ring.
- The scene threads are cut. The four cards are re-pinned in a square on bare cork and strung into a closed loop in the narration's order: sky, ships, system, earth.
- The links get their icons (dry years, grain ships, targets, cut rope, crossed-out tin, empty jar), a cracked lintel with a camera shake, then a brass bead running round the loop. A crown in its path is shoved aside.
- "Year 8 of Ramesses III / about 1177 BCE" on the Medinet Habu wall, then a timeline band widening to about 1200–1150 BCE with two generation brackets.
- Nine name cards slide into three piles. PLACED: Peleset, with a thread to five Philistine towns. GUESSED: Sherden, Shekelesh, Lukka, each with a "?" place. UNKNOWN: the other five, the largest pile.
- A row of silhouettes (raiders, hired soldiers, a family with a cart, a figure leaving a burned gate), then "?" cards at Pylos, Ugarit and Hattusa. The prow card gets ACCUSED / AND VICTIM.
- The dark lifts off the map; iron blades appear, a Phoenician ship trails a line of simple letters, and small new kingdoms wash in. Then A CHAIN, NOT A KILLER and the CASE CLOSED stamp.

**The hand-off:** the board empties to the Troy pin, we push in on it ("no thread"), then the walled city on its hill above the straits ("about 1180 BCE") and a blank tablet on a nail. Next, a lyre whose lines draw a fleet crossing to the city, with ten tally strokes for the years of war. Then nine layer lines under Troy with "memory?" / "invention?". It ends on NEXT CASE: TROY and the end card, held 8 s after the last word while a thread finally runs to the Troy pin.

**Changes from the plan:**
- Cards can't turn in the kit, so they are re-pinned in a square instead.
- The poet is a lyre, not a figure, to avoid any elbow problems.
- The two name-pile shots are merged into one to avoid a jump cut.
- A few short cutaways were dropped because their sentences were too short.

**For the other chapter builders:** `board.push` puts the camera in the wrong place on some moves (one test ended at (508, 268) instead of (960, 811)). My modules use their own camera helper (`ch7_push`).

Busiest frame is about 0.36 s, well under the 1.2 s limit. The ch7 preview sheets total 2.5 MB and the chend sheet 0.7 MB.

Files are in `films/bronze`:
- src/ch7.py
- src/chend.py
- preview/ch7_a.jpg
- preview/ch7_b.jpg
- preview/ch7_chend.jpg

RESULT.md (shot list, helpers, notes) is in the repo root.

RUN COMPLETE


---

# RESULT: ch7 (FILE 7, The Verdict, p92-p103) and chend (hand-off, p104-p107)

New files: `films/bronze/src/ch7.py`, `films/bronze/src/chend.py`, and the preview sheets `films/bronze/preview/ch7_a.jpg` and `ch7_b.jpg` (ch7, 2.5 MB together) plus `ch7_chend.jpg` (0.7 MB). No kit files were edited.

## Shots
**ch7:** FILE 7 card. Then:
- **9201:** threads run as each one is named.
- **9202:** a verdigris haze breathes round every pin; count slips land under the cards (2/2/1 OF 6, NEEDS A PUSH); Troy gets an empty pencil ring.
- **9301:** the scene threads are cut and fall.
- **9302:** the cards are pinned in a square on bare cork and the loop is strung: sky > ships > system > earth.
- **9401:** dry years, grain ships and targets hang on the saffron thread.
- **9402:** carts, walkers and boats on a coast.
- **9501:** cut rope, crossed-out tin ingot, an empty jar with "can't feed, arm or pay".
- **9502:** cracked lintel, and the camera shakes.
- **9601 and 9602:** a bead runs round the loop; A LOOP, NOT A LINE; a crown in the bead's path is shoved aside.
- **9701:** the Medinet Habu wall with "Year 8 of Ramesses III / about 1177 BCE".
- **9702:** a timeline band, about 1200 to 1150 BCE, with two generation brackets.
- **9801 (p98 plus p99's first sentence):** nine name cards move into PLACED, GUESSED and UNKNOWN. Peleset gets a thread to a sketch of five Philistine towns; Sherden, Shekelesh and Lukka carry "?" guesses.
- **9902:** raiders, hired soldiers, a family with a cart, and a figure leaving a burned gate.
- **10001 and 10002:** ACCUSED / AND VICTIM, then the bead passes through the prow card.
- **10101:** "?" cards beside Pylos, Ugarit and Hattusa.
- **10201 and 10202:** the dark lifts off the map; iron blades; a Phoenician ship trailing simple letters; small new kingdoms.
- **10301 and 10302:** A CHAIN, NOT A KILLER, then the CASE CLOSED stamp.

**chend:**
- **10401:** the board empties to the Troy pin.
- **10402:** push in on Troy, with "no thread".
- **10501:** a walled city on a hill above the straits, smoke and small ships, "about 1180 BCE".
- **10502:** a blank tablet on a nail.
- **10601:** a lyre whose lines draw a fleet crossing to a city, then ten tally strokes.
- **10701:** nine layer lines, "memory?" and "invention?".
- **10702:** NEXT CASE: TROY, then `board.end_card`. A thread finally runs to Troy during the 8 s hold.

## Changes from the plan
- I skipped the plan's road and silhouette cutaways where a sentence was too short for them.
- The cards are re-pinned in a square so the loop can follow the causal order (the plan's thread colours).
- The singer is a lyre, not a figure, to avoid any elbow risk.
- 9901 is merged into 9801 to avoid a jump cut.

## Helpers added
These are in ch7.py, and chend imports `ch7_push` and `ch7_slip`:
- `ch7_square` / `ch7_loop`: swap `board.CARD_POS` temporarily while drawing.
- `ch7_bead`, `ch7_slip`, `ch7_card_slip`, the icons, `ch7_push`.
- `ch7_names`: moving paper cards, done by updating `sk.papers` from `S.dyn`.
- The timeline, the coast and the Phoenician letters.

chend.py adds `chend_troy`, `chend_smoke`, `chend_galley` and `chend_lyre`.

## For other modules
- **`board.push` bug:** it misplaces the camera centre on some moves. For example, `push((1.9,606,550),(1.75,960,811))` ends at (508,268). Use your own eased camera.
- **Busiest frame:** about 0.36 s/frame for the sheets.
- **Opening shot:** 9201 is the full map board with no threads, starting at `card_end(92)`.

## Not done
- I could only afford a sweep check on 9602; the other shots were checked from 3-frame sheets.
- The Troy city (10501/10502) is serviceable but plain: the houses read as boxes and the hill is simple.

**Next step:** `python3 still.py x.jpg --sweep 1601 1616 0.5`, then refine `chend_troy`.
