# Task: build the SETS for film 3 (Isis and Osiris): new module films/osiris/src/sets_eg.py (+ demo_sets_eg.py)
Build design.md section 5c sets S2-S8, S10, S12, S13 (S1 the wall, S9 the tribunal and S11 the Duat are built by another
builder; don't build them): S2 the two lands (Nile valley cross-section: black field, river, red desert; flood variant
where the one accent-blue band rises over the field); S3 palace hall (papyrus-capital columns, throne dais; banquet
dressing with couches, tables, lamps; night variant lit by lamps); S4 the Nile at night (bank, reeds, moon as ochre disc;
Tanitic mouth and open-sea variants); S5 Byblos (shore with the young tree; spring; palace hall with the pillar; night
nursery with hearth); S6 the Delta marsh / Chemmis (papyrus thicket, channels; floating-island variant); S7 the
embalming place (bier under a canopy); S8 desert and hills (dunes, cliff, lone tree; riverbank with a hippo pool);
S10 the sky boat backdrop (a star band; thunder variant; the boat itself comes from props); S12 the desk (open
book, a stela drawing, a papyrus roll, lamp, with inset frames for small Delphi and Sais vignettes); S13 Sais / Philae
(temple pylon and sacred lake at night; island temple variant with doors shut). Follow film 2's set API exactly
(`set_xxx(sk, variant, t0, pre=False, dur=None, layer=..., ...)` returning anchors incl. ground(x) for every place a
figure stands, night level, glows, dyn, behind_layer). Egyptian architecture correct (columns, cavetto cornices,
pylons, mudbrick vs stone), the Nile olive-grey wash and ink strokes (never blue, except the flood band in S2's flood
variant, which is sk.red). Day scenes cream and sand; night scenes umber with ochre lamp glows.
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
