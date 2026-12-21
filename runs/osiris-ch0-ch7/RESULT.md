# osiris-ch0-ch7

Model: opus. Cost: $3.48. Turns: 61. Error: false (success).

I wrote the three modules, `ch0.py`, `ch7.py` and `chend.py`. All three render without errors at 0.3–0.5 s/frame. I checked them on preview sheets, but the voice isn't in yet, so every time is TM's estimate for now. No stubs were needed: `myth.film()` skips missing chapter modules, so I tested the three on their own.

- **`ch0.py`, p1–p6 (11 shots, starts at 0.0, no card):**
  - The opening frame: the hall at night inks from the lamps outward, with the open chest in the centre. The lid comes down on "nailed shut" and the cut comes as it closes.
  - The chest on the Nile at night, with no blue.
  - A hard cut to the wall at p2. The empty band is revealed only near the end of p2, on "how the killing is done", so it is on screen for about two to three seconds.
  - Plutarch's page and bust; the story timeline; the history timeline; four insets, each with a blank.
  - The tag demonstration: "PYRAMID TEXTS" appears on the wall on "label", then a cut to paper shows "PLUTARCH" with the Greek key strip.
- **`ch7.py`, p79–p82 (9 shots, first at `TM.ps(79) - 0.25`):**
  - The insets again, each blank marked and labelled as it is named.
  - The papyrus with a blank labelled "the murder".
  - The book beside a limestone fragment, then the two halves labelled "the murder" and "the meaning".
  - Philae at dusk with its doors shut, then the book page.
  - It ends on the empty register with the blue wedjat inking beneath the band.
- **`chend.py`:** continues the last picture. The camera draws back so the wall sits on the left, and the card inks on the right: "Myths in Ink", the blue rule, "Subscribe for more". The card never covers the empty band, and the lower right stays clear for YouTube's end-screen element.

**Changes from the plan:**
- **p2 empty register:** it is revealed at the end of p2 rather than at the start, to keep it to about two seconds.
- **p6 tag demo:** it uses the wall's king-only variant, so the empty register isn't shown a second time.
- **p79:** the "who leaves out what" table row isn't used; the labelled insets carry it.

**Two things to know:**
- **Blue wedjat placement:** it sits in the lower register, to the right. The gap between the two kites was too narrow to hold it.
- **Tag over carving:** the source tag has no paper backing, so on the wall it sits over carved lines. That will affect any chapter that tags the wall.

I didn't edit any shared module or another chapter's file, and I didn't commit anything. The helpers (screen-fixed overlay for the tag, key strip and card; the wall; the insets) live in `ch0.py`, and `ch7`/`chend` import them. Details are in `RESULT.md`.

**Next step:** once the real voice timings exist, re-run `python3 still.py /tmp/x.jpg --shots ch0` (and `ch7`, `chend`) and check that the cuts still land on sentence ends.

RUN COMPLETE


---

# RESULT: film 3 (osiris) chapter modules ch0, ch7, chend

New files (nothing shared was edited; nothing committed):
- `films/osiris/src/ch0.py`: p1-p6, 11 shots, starts at 0.0, no card
- `films/osiris/src/ch7.py`: p79-p82, 9 shots, first shot at TM.ps(79) - 0.25
- `films/osiris/src/chend.py`: the end card, from TM.pe(82) + 1.0 to the end

All times come from TM. The voice is not in yet, so times are estimated for now.

## Shots
- 001 p1: the hall at night inks outward from the lamps, with the open chest; push-in. The lid comes down on "nailed shut", and the cut comes on the close.
- 002 p1: the shut chest on the Nile at night. No blue.
- 003 p2: hard cut to the wall, close on the king's register.
- 004 p2: the kites over the bier, then up to the whole wall: the empty register is seen whole for about 2-3 s on "how the killing is done".
- 005 p3: Plutarch's page; a couch, the chest and a nail ink on their words; pull back; his bust inks on "a Greek".
- 006 p3: limestone with ruled, empty text columns ("not write it down").
- 007 p4: the story timeline; each mark inks on its word, and Isis, Horus and Set are lettered as named.
- 008 p5: the history timeline with a travelling camera (PT, Hymn, CB, Herodotus, Plutarch, each with an emblem or bust), then a pull back.
- 009 p6: four insets, each with a blank marked.
- 010 p6: the wall ('king' variant); the PYRAMID TEXTS tag appears on "label".
- 011 p6: cut to paper (the hall again) with the PLUTARCH tag and the Greek key strip.
- 701 p79: the insets again; each blank is marked and labelled as named.
- 702 p79: the papyrus (Horus and Set before Ra) with a blank labelled "the murder".
- 703 p80: the Loeb volume and a limestone fragment, edges touching.
- 704 p80: paper half (the chest) and stone half (Osiris enthroned), labelled "the murder" / "the meaning".
- 705 p81: Philae at dusk, doors shut, with a label.
- 706 p81: the book page; a couch and the chest ink in.
- 707-709 p82: the blank band; the kites; the whole wall with the blue wedjat inking beneath the band (lower register, right).
- 800 chend: continues 709. The camera draws back so the wall sits on the left, and the card inks on the right: lotus border, "Myths in Ink", blue rule, "Subscribe for more". The lower right is left clear for YouTube.

## Changes from the plan
- The empty register at p2 is only revealed at the end of the part, keeping it to about two seconds. The p6 tag demo uses the wall's 'king' variant so the register is not shown again.
- The p79 versions-table row is not used; the insets carry it. The papyrus gets its own shot instead.
- In chend the card sits beside the wall, never over it, so the band stays empty.

## Helpers
These are in ch0.py and imported by ch7/chend:
- ch0_scr / ch0_overlay: screen-fixed tag, strip and card over a moving camera
- ch0_wall
- ch0_insets
- ch0_desk_bg
- ch0_page_pics
- ch0_tl_icon
- ch0_key_strip

ch7.py adds ch7_eye and END_CAM.

## Checks
I ran still.py --shots for ch0, ch7 and chend (the other chapters were missing; myth.film() skips them, so no stubs were needed) and looked at the sheets. Speed is 0.3-0.5 s/frame; the busiest frames are about 0.5.

## For others
- p6 shows PYRAMID TEXTS on the wall, then PLUTARCH on paper with the key strip.
- The tag can sit over relief lines on the wall.

## Next step
Once the real voice timings exist, re-run `python3 still.py /tmp/x.jpg --shots ch0` (and ch7, chend) and check the cuts on sentence ends.
