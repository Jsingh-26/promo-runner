# Task: build the BEASTS, BIRDS, BOATS and PROPS for film 3 (Isis and Osiris): new module films/osiris/src/props_eg.py (+ demo_props_eg.py)
Build everything in design.md section 5b: kite (Isis/Nephthys as kites: flying, hovering wings fanned, perched; clearly
not a swallow), swallow, hippopotamus (two in the river; one submerging), crocodile (half-submerged), Ammit (papyrus-skin
style: flat ochre/sienna fills with ink outline), three distinct Nile fish with label anchors, scorpion; THE CHEST
(man-length, slightly coffin-shaped, ornamented lid: open, closing, closed, sealed with ochre lead, floating with the one
blue line under it, inside the tree in cutaway, opened); the tree and pillar sequence (bush > great trunk with chest in
cutaway > dressed pillar in a hall > pillar wrapped in linen); boats (papyrus skiff with paddler anchor; sea-going ship
with sail; Ra's sun boat with a prow anchor for Set spearing and a wavy serpent line below; the ferry; two "stone" boats,
one sinking); the wedjat eye in exact standard form (eye, brow, falcon cheek-mark, spiral) in accent blue (sk.red);
balance and feather (reuse film 2's balance if beasts.py has one) with heart-jar and plume; djed pillar; the Osiris bed
(wooden tray in Osiris's outline with barley shoots); small props: crook and flail, white crown, diadem and cow-horn helmet,
gold ring, harpoon with line, lettuce bed, gold disc, sealed papyrus letter roll, lock of hair, lead ladle with ochre glow,
linen bandage roll, headless flint statue, healing statue with water basin, lotus pair. Each with draw-in timing (t0, dur)
and simple dynamic motion where a shot needs it (kite wings, floating bob, hippo submerging, ship rocking, eye lifting away).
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
