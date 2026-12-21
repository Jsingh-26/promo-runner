# bronze-script-1

Model: opus. Cost: $4.52. Turns: 55. Error: false (success).

I've written the full narration script and shot plan for film 2. It comes to 3,699 words in 107 parts, about 27 minutes with cards, and has 228 shots. The checks pass: every part is 25 to 60 words and at most two sentences, and every shot runs 5 to 9 seconds. Nothing was committed, and I didn't test anything in Kokoro.

- **Chapters:** they start at parts 1 (cold open), 6, 16, 31, 55, 64, 81 and 92, with the hand-off at 104.
- **Re-hook falls before the middle:** the ox-carts land at part 44, about 11:30, which is 42% of the way in. They have to come after the cross-examination of the wall. The Ashkelon infants then land around 13 minutes, at the actual midpoint.
- **Cold open:** the first line asks who brought down every palace in one lifetime. The ox-carts are teased by about 0:45 ("Invaders do not usually bring their children.").
- **Quotes:** five Breasted lines, 49 words in total. Each was read word for word on two separate archive.org scans of the 1906 edition, and the URLs are in the quotes record in `script.md`. I added the wall's own list of fallen kingdoms, which names Carchemish, so the cross-examination uses the witness's own words. I dropped "Their hearts were confident" to stay under budget.
- **Checked now that the plan couldn't:**
  - Carchemish did continue: a son of its last Hittite viceroy later called himself Great King.
  - The Uluburun tin was about two thirds from the Taurus Mountains and nearly a third from Central Asia.
  - Mycenae had a hidden stairway to an underground cistern, built around 1200 BCE.
  - Tiryns' lower town grew after its palace fell.
  - A king of Ugarit wrote to Egypt about severe hunger. This is new in the script.
- **Wording changed to stay true:** the Ugarit letter details that couldn't be confirmed (troops away, "seven ships") are cut. Pylos is "rowers by the hundred". Merneptah is dated as "about thirty years before" Ramesses III rather than by a year.
- **Board rule:** when a new suspect's threads go on, the previous ones wind back onto their card, so no more than six show before the verdict.
- **Still unverified:** the wreck's depth ("some fifty metres"), the Gordion-to-Hattusa distance ("some two hundred kilometres") and the Troy VIIa details. Next steps are to check those two distances on a map, then test parts 3, 32, 37 and 40 in Kokoro, since they hold the most names.

`script.md` also lists all 13 changes from the story plan, covers the Short and the two spares, and has the full YouTube package with the ChatGPT thumbnail prompt. I kept the plan's title because it carries both search phrases and matches the promise on film 1's end card.

I also wrote two helper files, `assemble.py` and `assemble_sec6_9.md`, which build `script.md` from the data files. To change anything, edit the `.py` files and run `python3 build_parts.py && python3 assemble.py`. `RESULT.md` has the summary.

Files are in `films/bronze/plan/`:
- parts_plain.py
- build_parts.py
- parts.py
- shots.py
- script.md
- assemble.py
- assemble_sec6_9.md

RUN COMPLETE


---

# RESULT: Lost Worlds film 2 (Bronze Age Collapse), script and shot plan

**Files** (in `films/bronze/plan/`): `parts_plain.py`, `build_parts.py`, `parts.py`, `shots.py`, `script.md`, plus the writing aids `assemble.py` and `assemble_sec6_9.md`. Regenerate with `python3 build_parts.py && python3 assemble.py`. Nothing committed.

**Numbers:** 3,699 words, 107 parts (26 to 47 words, at most two sentences), 228 shots of 5 to 9 s. About 27:05 at 140 wpm, cards included. Chapters start at p1, p6, p16, p31, p55, p64, p81, p92 and p104 (hand-off). The re-hook is p44 at about 11:30, 42% in.

**Quotes** (Breasted 1906 only, 49 words). Each was read word for word on two archive.org scans; URLs are in the quotes record.
- "Their main support was Peleset, Thekel, Shekelesh, Denyen, and Weshesh." (IV §64)
- "Not one stood before their hands, from Kheta, Kode, Carchemish, Arvad, Alasa, they were wasted." (IV §64)
- "They came with fire prepared before them, forward to Egypt." (IV §64)
- "I slew the Denyen in their isles" (IV §403)
- "to keep alive that land of Kheta" (III §580)

**Newly verified:** the Breasted wording; Carchemish's kings continuing; the Uluburun tin split; the Mycenae cistern; Tiryns' lower town growing; the Ugarit famine letter.

**Changes from the plan** (13, listed in script.md): slot 2 Jan; about 27 minutes; ox-carts teased in the cold open; one quote added, one dropped; unverified Ugarit details cut; only exhibits I, K and L read aloud; old threads wind back so no more than six show at once.

**Unverified:** the wreck's depth ("some fifty metres"); the Gordion to Hattusa distance ("some two hundred kilometres"); Troy VIIa details.

**Next step:** check those two distances, then test p3, p32, p37 and p40 in Kokoro.
