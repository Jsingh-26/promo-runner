# osiris-script-2

Model: opus. Cost: $3.33. Turns: 54. Error: false (success).

I've written all five files for the Osiris film. Every quotation the film uses matches its public-domain translation word for word. Chapter V (the Contendings) is still unchecked against Lichtheim.

- **`parts_plain.py`:** the 82 narration parts in the design's order. It runs to 3,387 words, about 21:10 with the six chapter cards and the opening lead, inside the 3,250–3,450 range. Every section is within 13 words of its budget; Chapter V is the furthest over, at 673 against 660.
- **`shots.py`:** 177 shots, one to three per part. I added a `TAG` dictionary that gives the corner source label for every part, since the shot format has no column for it.
- **`short.md`:** the Short and Reel narration is 127 words, about 47 seconds, opening with "The Egyptians never wrote down how Osiris died." It has a vertical shot list, title, description and hashtags.
- **`package.md`:** title, description, chapter times worked out from the word counts, sources with URLs, 15 tags, pinned comment and the thumbnail image prompt.
- **`checks.md`:** the [verify] results, the quotation table, word counts and runtime, and the pronunciation table for the voice.

**Quotations:** sacred-texts.com and the University of Pennsylvania site refused automated access. I checked the same translations on penelope.uchicago.edu, archive.org, Project Gutenberg and Lexundria instead, and the cards should be compared against those pages once more before rendering. One detail: the line about the devourer at p75 is spoken by the gods, not Thoth, so the script says "the gods add".

**Changes to the design's facts:**
- **"Sixteen" pieces:** dropped, because I couldn't confirm it. The script now says fourteen, twenty-six, or up to forty-two.
- **Abydos festival:** confirmed in Breasted (1912), who says the official "passes over the death of the god in silence".
- **Chester Beatty papyrus:** no reliable find date, so the script says only that it was published in 1931.
- **Philae:** worded as "it is said" closed in the 530s, the traditional date from Procopius.
- **Plutarch's order:** in his version Horus is already born when Set finds the body, so p38 says Isis hides the chest "in a lonely place" rather than in the Delta marshes.

**Other choices:**
- **Dates** are spoken as "about twenty-three fifty before Christ" or "around the year one hundred after Christ"; no BCE or CE is sent to the voice.
- **"Set"** never starts a sentence where the voice could read it as the verb.
- **p26** gets its own label, "SHABAKA STONE, c. 710 BCE", because the line quoted there comes from that stone.

**Still to do:**
1. Read Lichtheim II pp. 214–223 against parts 54–70. I wrote that chapter in my own words as the design requires, but could only check it against a Wikipedia summary and general knowledge. `checks.md` lists the details to look at, such as the cattle/office pun and the bowl of flour.
2. Before publishing, recompute the chapter times in `package.md` from the final audio.

`RESULT.md` is at the repo root, outside `films/osiris/plan/`, because the run rules required it there.

RUN COMPLETE


---

# RESULT: Osiris film 3, writer's pass

## What I did
Wrote the narration, the shot list, the Short and the YouTube package for "Isis and Osiris: The Whole Story of Egypt's Greatest Myth", following `films/osiris/plan/design.md`. I also checked every quotation word for word against full-text copies of the same translations.

## Files created (all in films/osiris/plan/)
- `parts_plain.py`: 82 parts in the design's order. 3,387 words, about 21:10 at 2.72 words/s with the six chapter cards.
- `shots.py`: 177 shots, with 1 to 3 per part. It also has a `TAG` dict that gives the source tag for every part.
- `short.md`: the Short and Reel. The narration is 127 words (about 47 s), with a vertical shot list, title, description and hashtags.
- `package.md`: the title, the full description with chapter times worked out from the word counts, the source URLs, 15 tags, the pinned comment and the thumbnail prompt.
- `checks.md`: the [verify] results, the quotation table, the word counts and runtime, and the TTS spelling table.

## Choices made
- Dates are spoken as "about twenty-three fifty before Christ" or "around the year one hundred after Christ". No BCE or CE is sent to the voice.
- I dropped the "sixteen pieces" figure because I could not confirm it. The script says "fourteen, twenty-six, up to forty-two".
- No find date is given for the Chester Beatty papyrus. The script says only that it was published in 1931.
- p26 gets its own corner tag, "SHABAKA STONE, c. 710 BCE", because the line quoted there comes from the stone.
- Section totals are within 13 words of the design's budgets. Chapter V is 673 words against 660.

## Not finished / next steps
1. Chapter V (the Contendings) is paraphrase only, and I could not check it against Lichtheim II pp. 214-223. Next step: read those pages once against p54-p70. `checks.md` (a) lists the points to look at.
2. sacred-texts.com and africa.upenn.edu blocked automated access. I confirmed the same texts on archive.org, Gutenberg and Lexundria instead. Before rendering, the card builder should eyeball each card against the URLs in `checks.md` (b).
3. Before publishing, recalculate the chapter timestamps in `package.md` from the final audio.
