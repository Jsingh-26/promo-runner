# osiris-ch3b

Model: opus. Cost: $3.72. Turns: 59. Error: false (success).

I've written `films/osiris/src/ch3.py`: chapter III, p30–p43, 37 shots counting the chapter card. It runs from 472.6 s to 709.9 s, where chapter IV's card begins. The real voice timings are already in, and every time is taken from TM. I rendered preview sheets in /tmp, looked at them, fixed what was wrong and re-rendered. The full chapter now renders without errors, at about 0.22 s/frame on average and about 0.6 s for the slowest frame I measured. No other file was changed and nothing was committed. `RESULT.md` has the shot list and notes.

**What the chapter shows:**
- **Search, hymn and kites:** the hymn is a kite cut into the wall with Budge's lines on a slip. Two kites sit at the bier, Isis under the throne sign and Nephthys under the house-and-basket sign.
- **Byblos:** the chest reaches Byblos on the map, then lies in the heather on the blue line. The bush grows into a trunk with the chest visible inside, and the trunk becomes the king's pillar.
- **The nursery:** the nursery fire is ochre. The swallow circles the pillar, the queen screams, then comes the Persephone cross-link card. The pillar is cut open, the wrapped wood is honoured, and the djed card carries its "?".
- **The dividing:** Set finds the chest by moonlight. Fourteen marks spread on the map and no body is shown.
- **Ad-safe parts:** p40 shows only the skiff, then a card with the three labelled fish, then the body whole on the wall. p42 shows only the kite hovering over the bier, at night and then on the wall.
- **The ending:** the empty register returns, Osiris stands in the dark, and Isis walks into the papyrus as the camera pulls back to Set on his throne.

**Where I departed from the plan:**
- **No source tag on 373, 374 and 403:** these are the film's own comments, not Plutarch's.
- **Pieces table:** it reads "some Egyptian lists: 42", matching the narration. I dropped the unverified "16".
- **Mid-sentence cut at "she herself would":** this breaks the cut-on-sentence-ends rule, but it keeps Isis from being on screen together with the swallow she turns into.
- **First mummy (p41):** I showed a row of copies on the wall instead of the paper embalming shot, so the whole part stays in the Egyptian look.
- **The last two shots are one:** Isis and Set share a single shot, because on its own the Set shot would have lasted only 1.7 s.
- **No bow for Set:** the cast kit has no bow, so he is "hunting" without one.

**Worth a look in review:**
- **Mourners' arms (322 and 411):** they use the kit's `mourn` pose and look fairly straight.
- **Set in the last shot:** he reads quite small behind the papyrus stems.
- **Copied code:** the overlay helpers (source tag, key strip, quote slips) are copied from ch2.py with a `ch3_` prefix, not imported, because the brief forbids imports from other chapters.

RUN COMPLETE


---

# RESULT: ch3.py (film 3, chapter III "The Pillar at Byblos", p30-p43)

Created `films/osiris/src/ch3.py`. That is the only file added; no other files were changed and nothing was committed. All times come from TM, using the real voice timings.

## Shots (start part: what it shows)
- Card III (p30). 301 (p30): Isis kneels and cuts a lock of hair. 302: she walks past a man and a woman with a jar. 303: three children point.
- 311 (p31, HYMN): a kite cut in the wall over the marsh, with the Louvre label. 312: Budge's lines on a slip.
- 321 (p32, PT): two kites at the bier, with the house-and-basket sign and the throne sign. 322: two women mourners.
- 331 (p33): map with the drift line and the chest at Byblos, "(Lebanon today)". 332: the shore, the chest in the heather on the blue line, slip, "or, in other retellings, a tamarisk".
- 341 (p33/34): the bush grows into a trunk with the chest seen inside. 342: the king and the pillar. 343: Isis at the spring, a maid, the queen with the baby.
- 351 (p35): the baby on the ochre fire. 352: the swallow circles the pillar, with a slip. 353: the queen screams in the doorway.
- 361 (p36): the queen holds the child. 362: cross-link card with a small inset of a nurse by a fire.
- 371 (p37): Isis revealed, the court bows, the pillar is slit open and the chest freed. 372: the wrapped wood on a plinth between lamps. 373: map with ships on the Egypt–Byblos route. 374: djed card with "?".
- 381 (p38): Isis kneels by the opened chest (only linen shows). 382: Set walks by moonlight and stops at the chest. 383: fourteen marks spread on the map.
- 391 (p39): versions table. 392: tomb marks up the river, with 'a tomb of Osiris'.
- 401 (p40): skiff and crocodile. 402: three-fish card (fish, their names and the Q9 slip, nothing else). 403: the body whole on the wall.
- 411 (p41, PT): the gathering, Anubis, Thoth. 412: the first mummy and a row of copies.
- 421 (p42, HYMN): a kite hovers over the bier at night. 422: the same scene on the wall.
- 431 (p43): the empty register again. 432: Osiris standing in the umber dark. 433: Isis walks into the papyrus; then a pull back shows Set enthroned far off (REV).

## Changes from the plan
- 373, 374 and 403 have no source tag: these lines are the film's own comment.
- The table says "some Egyptian lists: 42" to match the narration (the "16" is dropped).
- 352 cuts mid-sentence at "she herself would", so that Isis is never on screen together with the swallow.
- 412 shows a row of mummy copies on the wall, not the paper embalming shot.
- Set carries no bow, because the cast kit has no bow.

## Helpers
`ch3_hud`, `ch3_slip`, `ch3_baby`, `ch3_sign`, `ch3_tomb`, `ch3_wall_bier`, `ch3_card_paper`, `ch3_static`. The overlay code is adapted from ch2.

## Performance
The busiest frame takes about 0.6 s (the first frame of 312). The sheet average is 0.22 s/frame.

## Notes / next step
In the 322 and 411 reliefs the mourners' raised arms are the kit's `mourn` pose and look fairly straight. The owner should look at those frames.
