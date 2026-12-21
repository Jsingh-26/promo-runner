# Task: the sets (Lost Worlds film 2 kit, part 2 of 3)

Read films/bronze/plan/kit-common.md first and follow it. Your files: films/bronze/src/sets_ba.py (new) and
films/bronze/src/demo_sets_ba.py (new), sheets films/bronze/kit/sets_*.jpg. You may import helpers from sets.py, ink2,
pal (read-only use; never edit them). Each set is a function `set_xxx(sk, variant, t0, pre=False, dur=None, layer=0,
x0=0, width=1920, tod='day', ...)` like film 1's sets (read set_misenum and set_section in sets.py for the pattern):
uses layer..layer+8, draws itself over `dur` seconds (or is already there with pre=True), and returns anchors (ground
height at x, door/stage points, a 'behind_layer' for figures, light points) so chapter builders can place figures.

Sets (story-plan.md sections 3 and 5; each with 2-3 variants: wide, closer, and any state change named):
1. The Medinet Habu wall at Thebes: a temple wall of sandstone blocks in raking light, (a) columns of hieroglyph-like
   text (abstract signs in our own hand, never real copied inscriptions), from which five name-cartouches can lift off,
   (b) relief registers redrawn simply in our own line: Egyptian archers and chariots in profile, the land battle with
   ox-carts with solid wheels carrying women and children in the corner (that detail must be pushable-into and read
   clearly), ships with bird-head prows in the sea battle; figures stylised, never traced; violence wide and abstract.
2. A Mycenaean citadel (Mycenae/Tiryns type): Cyclopean walls, a gate with a relieving triangle over the lintel, the
   palace megaron with its round hearth; variants: whole and lived-in; burned (soot washes, fallen beams, no bodies);
   shrunk/afterwards (a few huts among the ruins).
3. The Pylos archive room: clay tablets in baskets on shelves and benches, a doorway; variant: after the fire (tablets
   baked hard, charred beams).
4. Ugarit: the harbour with a mole and moorings (variant: empty moorings), and a merchant's house courtyard.
5. Hattusa: the great stone gate (lion-gate type) in the hills, and an empty hall with bare rooms (variant: burned later).
6. A palace storeroom with tall jars and a scribe's corner (shared by chapters 1 and 6).
7. Ashkelon: a simple early Iron Age house in plan view (drawn as an excavation plan) with four small marks under the
   floor (no bodies: just small marks and a label slot).
8. The Uluburun wreck: a cutaway of a merchant ship at sea (cargo hold visible: rows of oxhide ingots, jars) and the
   same ship on the seabed (variant), with a calm sea surface.
9. Two neutral grounds used under objects and maps: a paper ground and a tinted ground per chapter (wall stone, cracked
   earth, pale straw, clay).
10. demo_sets_ba.py: a sheet per set (all variants, and a mid-draw frame), plus each set with a figure-size marker at its
    anchors so scale reads.

Quality notes: these are the film's places; each should have depth (foreground, middle, back), a clear focal point,
and light (raking sun at Thebes, harbour light at Ugarit, hill haze at Hattusa). Keep line weights consistent with film
1. Keep it calm enough that thread, tags and captions laid over it still read.
