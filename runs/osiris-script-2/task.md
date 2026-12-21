# Task: write the narration, shot list, Short and YouTube package for "Isis and Osiris: The Whole Story of Egypt's Greatest Myth"

This repo (Jsingh-26/kids-video-jobs) holds the code for a YouTube channel's narrated myth films (channel Glow Films,
series "Myths in Ink", adult US/UK audience, not made for kids). Film 3's DESIGN is in `films/osiris/plan/design.md`:
read it whole first. It was made by a planner; you are the WRITER. Follow it: its point of view, structure, part
table (82 parts, word budgets, open loops, reversals), quotation list (section 2b, copy quotes exactly), copyright
rules (paraphrase-only sources stay paraphrased), the look and kit (sections 4-6), the Short (7), the package (8),
accuracy notes (9), and the hand-off checklist at its end.

Format references from film 2 (Ragnarok), for FORMAT only (never reuse its wording or pictures):
`films/osiris/plan/ref/parts_plain.py`, `ref/shots.py`, `ref/ragnarok-sec7-shorts.md`, `ref/ragnarok-sec8-package.md`.

## Write these files (all under films/osiris/plan/)
1. `parts_plain.py`: `PARTS_PLAIN = [(marker_or_None, text), ...]`, 82 entries, exactly the design's parts in order.
   Markers: "COLD OPEN", "WHAT THIS FILM DOES", "CHAPTER 1: <title>" ... "CHAPTER 6: <title>", "WHAT WAS LEFT OUT".
   This is the final narration, read aloud by a British male TTS voice at 2.72 words/s and shown as captions.
   Total 3,250-3,450 words. Write for the ear: concrete, vivid, varied sentence length, no lists of more than three,
   no parentheses, no abbreviations (write "about 100 CE" as "about a hundred years after Christ" or "around the year 100";
   pick one dating style and keep it), numbers as words where a voice would say them, every name pronounceable.
   Every sentence must hold attention: this channel earns by watch time. Each chapter ends on its reveal (REV).
   Quotations are read inside the sentence with the translator named the first time (e.g. "in Babbitt's translation").
   Advertiser-safe ceilings at the parts the design marks: state, don't dwell.
2. `shots.py`: `S = {1: [(set, figures/action, camera, card text), ...], ...}` for every part, 1-3 shots per part,
   in the style of ref/shots.py, using the design's sets, cast, props, card types, accent rules and source tags.
   A new picture every 6-12 s; things named appear as they are named; violence stated, not shown; arms bend naturally;
   seats/ground drawn before figures; no ghost figures; text never overlaps text. Opening frame and end card per design 6.
3. `short.md`: the one Short (vertical, under 60 s, also an Instagram Reel): its own narration text (110-140 words,
   hook in the first sentence), shot list (which film shots, re-framed for vertical, or new), title, description, hashtags.
4. `package.md`: YouTube title, full description (first two lines hook + search terms; then chapters with timestamps
   computed from your word counts at 2.72 words/s + 4 s per chapter card + 1.5 s cold-open lead; then sources list with
   translators and URLs from the design; a short "about the series" line; no links other than the source URLs),
   12-15 tags, pinned comment, and a detailed ChatGPT image prompt for the thumbnail (ink-and-wash look per the design,
   1280x720, max 4 words of large text, readable at phone size).
5. `checks.md`: (a) each [verify] item in the design: what you checked, at which URL, the result, and how the
   script words it; (b) each quotation used: part number, exact text, source page URL you re-read to confirm it;
   (c) final word count per section and total, and estimated runtime; (d) a TTS spelling table: every name or
   foreign word a British English TTS voice may say wrongly, with the intended pronunciation (respelling and IPA).

Verify facts and quotes against public web pages (sacred-texts.com, penelope.uchicago.edu Plutarch/Babbitt,
gutenberg, museum pages). If a quote cannot be confirmed, paraphrase it instead and say so in checks.md.
Do not edit anything outside films/osiris/plan/. Budget is limited: work directly, no needless exploration.
