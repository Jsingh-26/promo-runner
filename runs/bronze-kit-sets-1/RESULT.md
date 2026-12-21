# bronze-kit-sets-1

Model: opus. Cost: $5.52. Turns: 65. Error: false (success).

All nine sets are built and the eight contact sheets are rendered. I looked at every sheet and fixed what read badly. The strongest pieces are the Medinet Habu wall, the citadel gate, the Ashkelon plan and the wreck cutaway. A few places still look plain (listed below). The busiest frame renders in 0.71 s, inside the 1.2 s limit, and every sheet is under 400 KB.

**New files** (no shared module was edited; sets.py, ink2.py and pal.py are only imported):
- `films/bronze/src/sets_ba.py`: the sets, with the full API in its docstring. Each set follows film 1's convention, uses layers `layer..layer+8`, draws itself over `dur` or is already there with `pre=True`, and returns its anchors.
- `films/bronze/src/demo_sets_ba.py`: renders the sheets.
- `films/bronze/kit/sets_*.jpg`: one sheet per group (wall, citadel, archive, ugarit, hattusa, store, ashkelon_wreck, grounds). Each has every variant, a mid-draw frame, and a tile with adult figures standing at the anchors so the scale reads.
- `RESULT.md`

**What's there:**
- **Thebes wall:**
  - Sign columns in our own abstract hand, with five cartouches. They can lift off: `cartouche_items()` draws a name that moves each frame, and the wall keeps an empty ring where it was.
  - The relief registers: ships with bird-head prows; the chariot and archers; ox-carts with solid wheels carrying women and children.
  - A push-in camera (`cam_oxcart`) and an 'oxcarts' close variant, so the cart detail reads clearly.
  - `wall_pre=True` keeps the bare wall already drawn so only the signs or reliefs ink on.
- **Mycenaean citadel:** wide view, gate with the relieving triangle, and the megaron with its round hearth. Each comes lived-in, burned (soot, fallen beams, no bodies) or afterwards (a few huts among the ruins).
- **Pylos archive** (room and shelf, before and after the fire), **Ugarit** (harbour, empty moorings, merchant's courtyard), **Hattusa** (lion gate in haze, carts leaving, empty hall, burned hall), **storeroom** (wide and scribe's corner), **Ashkelon** excavation plan with four small marks and empty label slots, **Uluburun** cutaway and seabed, and the five neutral grounds.

**What chapter builders need to know:**
- **Light names:** `tod` uses the module's own list ('day', 'raking', 'harbour', 'haze', 'dusk', 'fire', 'night'), not pal.LIGHT. The task said `tod='day'`; each set's default is the light it was drawn for ('raking' for the wall, 'harbour' for Ugarit, 'haze' for Hattusa).
- **Placing figures:** every set returns `ground(x)`, `fig_s(x)` (the figure scale at that spot), `behind_layer`, `focus`, `lights` and `night`, plus named points listed in each docstring.

**Still weak:**
- The citadel's wide view is bland: a big empty hill in front and a tiny gate.
- The archive room, the scribe's corner and the Ugarit courtyard are clean but plain.
- The relief horse and oxen are acceptable but stiff.
- The Hattusa carts face left and are drawn in the relief style.
- Drawn on from scratch, the wide sets spend most of their drawing time on stone, so a mid-draw frame shows mostly wall. Use `dur`, `ink_from` or `wall_pre` to avoid that.

**Next step:** add more to the plain interiors and give the citadel's wide view a stronger foreground, then re-run `python3 demo_sets_ba.py citadel archive ugarit store` from `films/bronze/src`.

RUN COMPLETE


---

# RESULT: Bronze kit part 2 of 3, the sets

## What I did
I built the film's places as `set_xxx(sk, variant, t0, pre, dur, layer, x0, width, tod, ...)` functions, using film 1's
`_Run` convention (layers layer..layer+8). Each one draws itself over `dur`, or is already there with `pre=True`, and
returns anchors. I rendered contact sheets for every set and looked at each one, and most went through 2-3 rounds of
fixes. I did not edit any shared module: sets.py, ink2.py and pal.py are imported read-only.

## Files (all new)
- `films/bronze/src/sets_ba.py`: the sets. Full API in its docstring.
- `films/bronze/src/demo_sets_ba.py`: renders the sheets (`python3 demo_sets_ba.py [wall citadel ...]`).
- `films/bronze/kit/sets_*.jpg`: 8 sheets, all under 400 KB. Each has every variant, one mid-draw frame and one
  scale tile (cast.py adult silhouettes at the set's `ground`/`fig_s`).
  - `sets_wall.jpg`: Medinet Habu wall. 'text' (sign columns in our own abstract hand, five cartouches),
    'text_close', 'lifted' (empty rings, plus `cartouche_items()` for the lift-off), 'reliefs' (sea battle with
    bird-head prows; land battle; ox-carts with solid wheels and women and children in the lower right), the
    `cam_oxcart` push-in, and the 'oxcarts', 'ships' and 'land' close variants.
  - `sets_citadel.jpg`: Mycenaean citadel, 'wide' / 'gate' (relieving triangle) / 'megaron' (round hearth), each with
    state 'lived' / 'burned' / 'after'.
  - `sets_archive.jpg`: Pylos archive, 'room' / 'shelf', each 'kept' / 'burned'.
  - `sets_ugarit.jpg`: 'harbour', 'empty' (empty moorings), 'courtyard' (merchant's house).
  - `sets_hattusa.jpg`: 'gate' (lion gate, hill haze), 'leaving' (carts going out), 'hall', 'hall_burned'.
  - `sets_store.jpg`: palace storeroom, 'wide' / 'scribe', plus state 'empty' for chapter 6.
  - `sets_ashkelon_wreck.jpg`: Ashkelon excavation plan ('plan', 'marks': four dotted marks with empty label
    slots), Uluburun 'cutaway' (labelled hold) and 'seabed'.
  - `sets_grounds.jpg`: 'paper', 'stone', 'earth', 'straw', 'clay'.
- Performance: the busiest frame renders in 0.71 s (the wall close-up); most take 0.2-0.4 s.

## What chapter builders must know
- Every set returns: `ground(x)`, `fig_s(x)` (the cast.put scale for an adult at that spot), `behind_layer`
  (figures there are overlapped by the foreground), `fig` (layer+10, in front of everything), `focus`, `lights`,
  and `night` (pass it to compose). Named points are listed in each docstring: cartouches, oxcart, ships, gate,
  hearth, moorings, marks/slots, labels for the cargo tags, and so on.
- `tod` uses this module's own light table, not pal.LIGHT: 'day', 'raking', 'harbour', 'haze', 'dusk', 'fire',
  'night'.
- Wall: `wall_pre=True` means the stone is already there and only the signs or reliefs ink on. To push into the
  carts, render 'reliefs' with `cam=an['cam_oxcart']`, or use the 'oxcarts' variant.
- Cartouche lift: `cartouche_items(u, k, x, y, s, L)` gives dynamic items for name k. Move it each frame from
  `an['cartouches'][k]`, with the wall built using `lifted=(k, ...)`.
- The accent (verdigris) is only a wash, on the glass ingots. Sets leave the accent ink free for thread and tags.

## What still looks weak (honest list)
- The citadel 'wide' view is bland: a big empty hill in the foreground, and the gate is tiny.
- The archive room, the storeroom 'scribe' corner and the Ugarit courtyard are clean but plain; they need more
  dressing or a closer camera.
- Relief animals (horse, oxen) are acceptable but stiff. The paired oxen overlap a little untidily at wide size;
  they read fine in the push-in.
- I checked the last changes on the final sheets: the seabed ingots now lie flat in rows, and the soot on the
  burned states is soft and two-toned. The Hattusa 'leaving' carts read, but they face left and are drawn in the
  relief style; a plain silhouette cart from the props run might sit better.
- With pre=False the wide sets spend most of their ink time on stone and joints, so a mid-draw frame shows mostly
  wall. Use `dur`, `ink_from` or `wall_pre`.

## Next step
Dress the plain interiors (archive room, scribe corner, Ugarit courtyard) and give the citadel 'wide' view a stronger
foreground and a bigger gate: edit `set_citadel` / `set_archive` in `films/bronze/src/sets_ba.py`, then re-run
`python3 demo_sets_ba.py citadel archive ugarit store` from `films/bronze/src`.
