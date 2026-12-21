# Task: build THE WALL, THE PAPYRUS skin and the CARDS for film 3 (Isis and Osiris):
# new modules films/osiris/src/wall.py and films/osiris/src/cards_eg.py (+ demo_wall.py, demo_cards_eg.py)
1. wall.py (design 4 "Who is speaking", 5c S1, S9, S11): (a) the limestone wall in sunk relief (extend the approach of
   stone.py: incised outline, figure slightly below the surface, raking light from upper left) with ruled registers,
   strict Egyptian convention figures (head and legs in profile, shoulders frontal, soft-curved arms, on a ruled
   baseline): king enthroned, two kites over a bier, Osiris lying at Nedyt's shore, trial of Set, offering bearers;
   empty text columns (ruled, empty or plain dashes: NO fake hieroglyphs); and THE EMPTY REGISTER (three registers, the
   middle band dressed stone with nothing cut in it) as a named function. (b) The papyrus skin: papyrus ground with
   crossed fibres and a torn edge, one long horizontal strip a camera travels along, flat ochre/sienna figures with ink
   outline, livelier, with simple shadow-puppet motion: S9 the tribunal (bench of nine gods on a shared baseline, Ra's
   larger seat; island and ferry variant) and S11 the Duat / Hall of Two Truths (umber; Osiris's kiosk throne; the scale
   at centre; the strip of forty-two judges), neater "Book of the Dead" variant. Figures here are your own flat,
   conventional silhouettes (gods with Set/falcon/jackal/ibis heads distinguishable at phone size).
2. cards_eg.py (design 5d): card furniture (plain double ruled border with a lotus-bud terminal at lower left that inks
   in from the bud; blue rule under references, via sk.red); chapter title card (4 s; Roman numeral + title) and a
   `chapter_shot` like cards.chapter_shot; quote card (English only, reference and "trans. Babbitt, 1936" lower right);
   the SOURCE TAG `ink_tag(sk, text, t0)` lower-left, appears whole, changes only on a cut, with the lower-left 420x90 px
   kept clear by cards/captions; maps: Egypt (Delta, Sais, Chemmis/Buto, Heliopolis, Memphis/Saqqara, Abydos, Thebes,
   Philae) and eastern Mediterranean (Delta to Byblos, dotted drift line; fourteen marks spreading), drawn from real
   coastline/river coordinates (simplified lon/lat you embed in the module; check them against a public map source);
   timelines (history form with the dates in design 5d; story form with six marks), the family tree (GEB + NUT >
   OSIRIS, ISIS, SET, NEPHTHYS; OSIRIS + ISIS > HORUS), the versions table filled row by row, the score strip, the word
   card (CATTLE = OFFICE) and the cross-link card ("Demeter at Eleusis: see Persephone and Hades"). Reuse cards.py
   helpers by import (text, label, fit_size, safe_cam, caption, quote layout) rather than copying them.
## Common rules for every kit builder (film 3 of Myths in Ink: "Isis and Osiris: The Whole Story of Egypt's Greatest Myth")
You build ONE part of the drawing kit for a ~21-minute narrated film drawn entirely in Python (ink and watercolour look,
1920x1080), for adult US/UK viewers on the YouTube channel Glow Films. It is a portfolio channel: drawings must look
crafted and beautiful, read clearly at phone size, and be accurate to Egyptian art and to the film's design.

Read first (in this repo, branch you are on):
- `films/osiris/plan/design.md` sections 4 (the look), 5 (kit; your part in detail), 6 (shot guidance). Section 3 tells
  you which parts use what. (If `films/osiris/plan/shots.py` exists, it has the per-shot list too.)
- Engine: `films/osiris/src/ink2.py` (docstring: items, layers, washes, night, Sketch API), `pal.py` (palette; accent
  ink = sk.red = EGYPTIAN BLUE, only for the flood water that takes Osiris, the Eye of Horus, and card rules),
  `myth.py` (timing; skim), `still.py`.
- Film 2's kit as the model of how kit code is written and called (read docstrings, reuse helpers by import, do NOT edit
  these files): `src/cast.py` (figure rigs: god/goddess/matron/infant/crowd; dynfig; `_elbow_bad` check; poses),
  `src/beasts.py` (bird, balance, boats/longship, sun disc, props), `src/sets.py` (each `set_xxx(sk, variant, t0, pre=,
  dur=, layer=, ...)` uses layer..layer+8 and returns anchors incl. ground(x), night, glows, dyn, behind_layer; figures go
  at layer+10 or higher and 10 layers apart), `src/cards.py` (cards, maps, timelines, labels, safe_cam),
  `src/stone.py` (carved relief: slab, raise_parts, worn_rect, man/seated relief figures), and the demo_*.py contact-sheet
  scripts. Film 2's Norse content (Odin, wolves, runestones) is NOT for this film: build Egyptian things.

Lessons from the owner's and Gemini's reviews of earlier films (apply them now):
no square right-angle elbows (arms bend naturally; keep the rig's elbow check on); figures never float: draw the ground,
seat, throne or baseline first, then the figure on it; no translucent or ghost figures (a figure gets its paper fill with
its first stroke); no floating head fragments; text never overlaps text and small text appears fast and whole; nothing
false is written in hieroglyphs (columns ruled and empty or plain dashes; only the djed, wedjat eye and Maat feather drawn,
as objects); violence stated, never shown, no blood; animal heads read in flat silhouette at 48 px head height.

Deliverables:
- Your module(s) as named in your task, each with a docstring listing every public function, its arguments, variants and
  anchors, so chapter builders can call them without reading the code.
- A `demo_<module>.py` in `films/osiris/src/` that writes contact sheets (JPEG, quality 85) to
  `os.environ.get('KIT_OUT_DIR', '/tmp/kit/<module>')`: every figure/prop/set/card and variant, drawn at its final state
  and at 2-3 mid-draw times, plus (for figures and props) a PHONE TEST sheet at 1/4 scale.
- Render your sheets, LOOK at them yourself (Read the JPEGs), and fix what is wrong: wrong anatomy, stiff or square arms,
  muddled silhouettes, figures floating, bad composition, ugly washes, slow frames. Iterate until they are good.
  Keep every frame under ~1.0 s to render on one core (measure; still.py prints s/frame).
- Do not put the JPEGs in the repo folder (keep them in /tmp). Do not edit any file you don't own.
- RESULT.md: the public API (short), what you could not finish, known weak spots, and render cost per frame.
Setup: `pip install numpy pillow` if missing; run from `films/osiris/src`. No paid tools, no network except reading
public reference pages if you must check an Egyptian detail.
