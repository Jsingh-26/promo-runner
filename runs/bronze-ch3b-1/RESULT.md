# bronze-ch3b-1

Model: opus. Cost: $4.20. Turns: 62. Error: false (success).

I've written `films/bronze/src/ch3b.py`: 20 shots covering p44–p54, starting at `TM.ps(44) - 0.25` with every cut on a sentence end. I rendered contact sheets over several passes and looked at each one, fixing problems until the sheets read cleanly. I could not check the cuts into ch3 and out to ch4, because neither module exists in the repo yet.

**Rendering speed:** shot 4402, the ox-cart close-up and the Short's key frame, renders at about 1.24 s/frame. That is slightly over the ~1.2 s target. Every other shot runs at 0.4–0.8 s/frame.

**The re-hook and the Short:** 4401 opens on the wide Medinet Habu reliefs. A lamp glow travels along the land battle while the camera pushes in to the ox-cart corner, and exhibit tag F swings on at "corner". It then cuts to the close-up of the carts, with tag F in the same place, so it reads as one move. There, verdigris rings mark the solid wheel, the oxen, and the women and children as each is named. The cart sits in the centre third of the frame, so it survives the vertical crop.

**The rest:**
- A lone raider runs across empty ground, then a whole community passes on the road.
- On the board, a card with a cart wheel reading "AND VICTIM?" is pinned under the prow card, and a dotted path wanders off the Aegean into a "?".
- The papyrus unrolls, the quoted line is lettered with its Breasted reference, and prisoners walk toward three strongholds.
- On the southern Canaan coast, the pottery, the cooking jug and the house plan appear as named, and five city dots are ringed. A name card follows: PELESET, the Philistines of the Bible.
- The Ashkelon plan draws itself. Its four marks under the floor are ringed one by one and tag H is tied on; no bodies are shown.
- Bar charts show the four infants' southern-European share with wide whiskers, then the share fading out over about two centuries.
- A family walks up to a house door at Ashkelon and stops.
- PELESET is boxed as PLACED. A sheet pairs Sherden and Shekelesh with Sardinia? and Sicily?, with arrows both ways and a "?".
- The threads run: Ugarit and Egypt solid, Pylos dotted, Mycenae and Tiryns with "no direct evidence". A thread flies toward Hattusa, stops short and drops slack, and the shot pulls back to the whole board.

**Where I departed from the plan:**
- **The prow card doesn't turn over.** The kit can't animate a paper card flipping, so a second pinned card carries the wheel instead.
- **The five Philistine towns are dots inside one ring.** Five separate rings overlapped at this map scale.
- **PELESET is boxed where it sits.** Name slips can't move, so it isn't slid into a box.
- **I added a short close-up shot for Mycenae and Tiryns.** The plan had no picture for that sentence.

**Next step:** once ch3 and ch4 land, render `python3 still.py --sweep 700 703` and `--sweep 869 874` and check both joins.

`RESULT.md` has the full shot table, the helpers I added and the board state at the end. It also says ch4 should pick up the board with tag F at (300, 520), the three threads, and the Hattusa thread hanging short at about (1050, 345).

Files are in `films/bronze/`:
- `src/ch3b.py`
- `preview/ch3b_1.jpg` to `preview/ch3b_4.jpg` (first, middle and last frame of every shot)
- `preview/ch3b_cuts.jpg` (the 4401→4402 cut)

`RESULT.md` is at the repo root.

RUN COMPLETE


---

# ch3b (Lost Worlds film 2, p44-p54): RESULT

**Files:** new `films/bronze/src/ch3b.py`. Previews in `films/bronze/preview/`: `ch3b_1..4.jpg`, which show the first, middle and last frame of every shot, plus `ch3b_cuts.jpg`, which shows the 4401→4402 match cut. Together they come to 1.2 MB.

## Shots
| id | from | shows |
|---|---|---|
| 4401 | ps(44)-0.25 | Medinet Habu reliefs, wide. A lamp glow travels along the land battle and the camera pushes in to the ox-cart corner (cam_oxcart). Tag F swings on at "corner". |
| 4402 | "Among the warriors" | Match cut to the 'oxcarts' close-up, with tag F in the same place. Verdigris rings mark the solid wheel, the oxen, and the women and children as each is named. The cart sits in the centre third for the Short. |
| 4501 | p45 | A lone feathered-crown warrior runs across empty ground. The camera tracks him. |
| 4502 | "This is not only" | A whole community on the road: two family ox-carts, walkers, an old man, warriors. |
| 4601 | p46 | Board: a small card is pinned under the prow card. It shows a solid wheel and reads AND VICTIM? |
| 4602 | "And it raises" | Map: a dotted path leaves the Aegean, wanders the sea and ends in a verdigris "?". |
| 4701 | p47 | A papyrus unrolls. The quote "I slew the Denyen in their isles" is lettered with its source (Papyrus Harris I, Breasted ARE IV §403). Three strongholds ink in and a column of prisoners walks toward them. |
| 4801 | p48 | Map of the southern Canaan coast. Icons for new pottery, a cooking jug on a hearth and a house plan appear as named. Five city dots appear, then one ring around them. |
| 4802 | "Most scholars" | Name card: PELESET / the Philistines of the Bible. Each line appears on its word. |
| 4901 | p49 | The Ashkelon plan inks itself. "2019 / ancient DNA / of ten people" and ASHKELON appear as named. |
| 4902 | "Four of them" | Close on the room: the four marks are ringed one by one, tag H is tied on, "under the floor". There are no bodies. |
| 5001 | p50 | Four infant bars with a verdigris share and wide whiskers, labelled "southern Europe". An "earlier" bar with no share is added. |
| 5002 | "Within about" | Bars along a timeline, with the new share thinning to nothing. |
| 5101 | p51 | Ashkelon houses by the sea. A family walks up to a door and slows to a stop. Lamp light and smoke, then a pull-back. |
| 5201 | p52 | The five names on the cork. PELESET is boxed in verdigris and marked PLACED. |
| 5202 | "The Sherden" | A pinned sheet: SHERDEN and SHEKELESH against rough outlines of Sardinia? and Sicily?, with arrows both ways and a "?". |
| 5301 | p53 | The first threads (madder, suspect one): Ugarit and Egypt solid, Pylos dotted. |
| 5302 | "Mycenae and Tiryns" | Close on those two pins: "no direct evidence". |
| 5401 | p54 | A thread flies toward Hattusa, stops short and drops slack. A dashed "far from the sea" measure runs from the coast. |
| 5402 | "The strangers" | Pull back to the whole board, with a "?" slip by Hattusa. |

## Changes from the plan
- **4601:** the plan had the prow card turning over. The kit can't animate a paper card, so a second pinned card shows the wheel instead.
- **4801:** the five towns are drawn as dots inside one ring. Separate rings overlapped at this map scale.
- **4802:** shown as a name card instead of a map label, so it reads cleanly.
- **5201:** PELESET is boxed where it sits rather than slid into a box, because slips can't move.
- **5302:** I added this shot; the plan had no picture for "Mycenae and Tiryns".

## Helpers I added
All are in ch3b.py: `ch3b_land`, `ch3b_fort`, `ch3b_pot`, `ch3b_jug`, `ch3b_houseplan`, `ch3b_isle`, `ch3b_papyrus_items`, `ch3b_ring`, `ch3b_keys`.

## Speed
- The busiest shot is 4402 (the oxcarts set as a BoardShot), at about 1.24 s/frame. That is slightly over the ~1.2 s target.
- Everything else runs 0.4–0.8 s/frame.

## Notes for other modules
- The board state at the end is: pins ALL, card 1, `ground='stone'`, tag F pinned at (300, 520), and threads from c1 to Ugarit, Egypt and Pylos (dotted). The Hattusa thread is left hanging short, at about (1050, 345).
- The 4401/4402 wall uses `set_thebes_wall` with `seed=101`.
- ch3 and ch4 were not in the repo, so I could not check the cuts at either end. Next step: render `still.py --sweep 700 703` and `--sweep 869 874` once ch3 and ch4 land.
