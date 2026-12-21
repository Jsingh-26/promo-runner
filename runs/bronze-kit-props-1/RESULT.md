# bronze-kit-props-1

Model: opus. Cost: $4.54. Turns: 46. Error: false (success).

I've written the props and ships module, the figures module, and the two demo scripts. All nine contact sheets render, and I looked at each one and fixed what read badly.

A busy test frame took 0.77 s on one core, under the 1.2 s budget. It had two ships colliding, a sailing merchant ship, ten rowers and six warriors.

**One thing must change before the film renders:** in this engine copy the accent ink is still Pompeii's ember orange. The markings on the sediment core and tree rings use the accent ink. My demo scripts switch it to verdigris (62, 138, 120) only while they run. The film's renderer has to do the same, or whoever owns the ink module has to change it. I didn't edit the shared modules.

**What exists** (everything in `films/bronze/src/`; the API is in each file's top docstring):
- **`props_ba.py`**:
  - **Exhibits:** every exhibit in the brief (ingots, scarab, both tablets, blade, headgear, ox-cart, machine and the rest). Each one can ink itself in, be already there, or move frame by frame.
  - **Tag anchors:** each exhibit returns a tag point for `board.py`.
  - **Markable pieces:** the sediment core and tree-ring slice have their own marking functions.
  - **Bronze forming:** copper and tin slide together, melt, and a blade draws out.
  - **Ships:** merchant, Sea Peoples, Egyptian and grain ships that sail, plus a wide collision.
- **`cast_ba.py`**:
  - **Figures:** Egyptians (live, or as relief carved on the wall), Sea Peoples as silhouettes with their headgear, the scribe, Hittites, porters, refugees, rowers and small silhouette falls, all with walk cycles.
  - **Groups:** the pharaoh's chariot, the family ox-cart, refugees leaving a gate, rowers, warriors and porters.
  - **How it's built:** it reuses the house figure rig in `cast.py`, so elbows stay soft. It adds its new poses to that rig's pose table while running, but doesn't edit `cast.py`.
- **`demo_props_ba.py`** and **`demo_cast_ba.py`** write the sheets to `films/bronze/kit/` (81–188 KB each): `props_exhibits`, `props_exhibits2`, `props_evidence`, `props_anim`, `props_ships`, `props_ships_strips`, `cast_figures`, `cast_walk`, `cast_groups`.

**Still weak:**
- The Egyptian wig is a little boxy and darkens the face area.
- Porters carry their jars and ingots up on a raised hand, not resting on the shoulder.
- The lion-head prow is small at ship scale, and the chariot horses' necks are thin.
- Nobody goes overboard in the collision; the falls exist only as separate small silhouettes.

`RESULT.md` has the details and the next step for each of these.

RUN COMPLETE
