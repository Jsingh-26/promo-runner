# osiris-ch4

Model: opus. Cost: $3.29. Turns: 65. Error: false (success).

I've written `films/osiris/src/ch4.py`: the chapter card plus 22 picture shots covering p44–p52, with every time taken from TM. I rendered contact sheets of every shot in /tmp, looked at them, and fixed what was wrong over three rounds. The last sheet looks clean. The one thing I couldn't check is how the last shot (422) hands over to chapter V, because `ch5.py` doesn't exist yet.

What the chapter carries, in order:
- **Chemmis:** the marsh, Isis nursing the child with a kite circling and the hymn's line on a slip, then Set watching from the desert cliff.
- **Herodotus:** at the island lake; a post on the bank lines up with the island and nothing moves.
- **The scorpion:** it comes in and retreats from the sleeping child. Isis cries out, the sun's boat stops in the sky, and Thoth appears. No harm is shown.
- **The healing statue:** on the desk, with water running down it.
- **The sign for "child":** the child with side-lock and finger to lips, then a Roman bronze read as "hush".
- **Osiris returns:** he inks in solid and umber-black, standing on the dunes facing the grown Horus, with both halves of Babbitt's question and answer.
- **The Eye on the wall:** a blue wedjat lifts away from Horus's face (p49). Thoth holds up the eye made whole, Horus gives it to the seated Osiris, and the eye hangs over the offering table (p50).
- **Plutarch's war:** it ends on Horus. Set is bound, then walks free leaving the rope on the ground. Horus takes the diadem with no blow shown, and Thoth gives Isis the cow-horn helmet.
- **The end (p52):** Set accuses Horus before the nine gods, Plutarch's page shows what he left out, and a papyrus roll on the desk unrolls by itself.

Where I departed from the plan:
- **p44 is on paper, not the wall,** following the shot plan even though the tag reads HYMN TO OSIRIS.
- **Herodotus is the bearded Greek figure `ch1.py` uses,** not a bust.
- **The two-fragments shot in p49 has no source tag.** The tag table says PT, but "some scholars think" is the film speaking, not the Pyramid Texts.
- **The p51 war has no moving sun for "many days".** The desert set already draws a fixed sun, so I left it out.

Frames average 0.31 s, about 0.5 s at the busiest. The helpers I built inside the module (screen-fixed tag and quote slips, a camera clamp so the paper edge never shows, labels, fragments, the unrolling roll) are listed in `RESULT.md`. Nothing else in the repo was changed.

Next step: once `ch5.py` is in, run `python3 still.py /tmp/x.jpg --shots ch4` from `films/osiris/src` and look at how shot 422 cuts to the chapter V card.

RUN COMPLETE


---

# RESULT: ch4.py (film 3, chapter IV "The Child in the Marsh", p44-p52)

**Done:** I wrote `films/osiris/src/ch4.py`, which defines `shots(TM)`. It is the only file I changed (plus this note). I did not touch any shared module or any other chapter. Every time in it comes from TM, so it will follow the voice once the real timings arrive. I rendered preview sheets to /tmp only, looked at them and fixed what I found. Busiest frame: about 0.5 s; average 0.31 s/frame.

## Shots
| id | starts | shows |
|---|---|---|
| card | p44 | IV / The Child in the Marsh |
| 401 | p44 | the marsh inks in; Isis walks into the papyrus; the word "Chemmis" (tag HYMN) |
| 402 | p44 s2 | HERO: Isis nursing the child in the thicket, a kite circling; slip with Q23 |
| 403 | "And Set is looking" | Set on the desert cliff, looking |
| 404-405 | p45 | Herodotus on the bank of the island lake; a post on the bank lines up with the island and nothing moves; ref "Herodotus 2.156" (tag HDT) |
| 406 | p46 | the child asleep, a scorpion comes in and retreats; Isis kneels at the cry; the sun boat stops in the sky; Thoth appears (no tag) |
| 407 | "Parents poured" | the desk: a healing statue with water running down it; Metternich Stela caption |
| 408 | p47 | the child on the Chemmis island; labels "side-lock", "finger to the mouth", "= 'child'" |
| 409 | "Greeks and Romans" | a Roman bronze of the child on the desk; "hush" |
| 410-411 | p48 | the grown Horus; Osiris inks in solid and umber-black, standing on the dunes; slips with both halves of Q10 (tag PLU + key strip) |
| 412 | p49 | the wall: Horus and Set face each other; a BLUE wedjat lifts away from Horus's face (tag PT) |
| 413 | "Some scholars" | the desk: two relief fragments (the rivals; the bier) slide together and are joined |
| 414-416 | p50 | the wall: Thoth with the eye made whole, then small amulet eyes; Horus gives the eye to the seated Osiris, slip with Q17; the offering table under the eye |
| 417-419 | p51 | the war, ending on Horus; Set bound, then he walks free and the rope lies on the ground; Horus takes the diadem (no blow), Thoth gives Isis the cow-horn helmet, slip with Q11 |
| 420-422 | p52 | Set accuses Horus before the nine, slip with Q12; HERO: Plutarch's page with Q13 lettered as it is read; the papyrus roll unrolling by itself |

## Changes from the plan
- **p44 is drawn on paper, not the wall,** as the shot plan has it, even though the tag says HYMN.
- **Herodotus is the bearded Greek figure ch1 used,** not a bust.
- **p49 sentence 3 (the fragments) carries no tag,** although the tag table lists p49 as PT. "Some scholars think" is the film's own voice.
- **The p51 war has no moving sun.** The dunes set already has a fixed sun, so "many days" is not drawn.

## Helpers added (in ch4.py)
- `ch4_hud`, `ch4_hud_dyn`, `ch4_slip`, `ch4_ref`: adapted from ch2's pattern, not imported.
- `ch4_safe`: keeps the camera inside the 1920x1080 drawing.
- `ch4_label`, `ch4_fragment`, `ch4_bank`, `ch4_roll_items`, `ch4_static`, `ch4_move`.

## For other modules
- **Last shot (422):** the desk with the roll opening fully along the bottom. It runs until ch5's first shot.
- **Not yet checked with ch5 in place:** ch5 does not exist yet, so the end of 422 has only been seen running long. Once ch5 is in, re-run `python3 still.py /tmp/x.jpg --shots ch4` and look at the end of 422.
- **Seeds:** the marsh seed is 4401, the island seed 4501, and the dunes reuse ch1's seed 1401.
