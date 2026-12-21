# Task: props (the exhibits), ships and figures (Lost Worlds film 2 kit, part 3 of 3)

Read films/bronze/plan/kit-common.md first and follow it. Your files: films/bronze/src/props_ba.py (new),
films/bronze/src/cast_ba.py (new), films/bronze/src/demo_props_ba.py, films/bronze/src/demo_cast_ba.py (new), sheets
films/bronze/kit/props_*.jpg and cast_*.jpg. You may import helpers from sets.py, cast.py, figs*.py, ink2, pal
(read-only use; never edit them). Every prop/figure is a function drawing at (x, y) with scale, angle and time
(t0, dur), drawable already there or inking itself in, with its pieces on separate layers where they move.

Props (the case's exhibits; story-plan.md section 5): oxhide copper ingot (the four-handled shape), tin ingot, blue glass
ingot; a gold scarab; a Linear B clay tablet (leaf-shaped, signs and small man-ideograms in our own hand) and a
cuneiform tablet (pillow-shaped, wedge signs); a bronze blade forming from copper + tin (copper and tin ingots slide
together, a blade draws out: an animated helper); an ox-cart with solid wheels and two oxen (wheels turn, oxen walk);
feathered crown and horned helmet as headgear pieces; a sediment core (a striped column with a dry pale band that can
be marked); a tree-ring slice of juniper (rings that can draw out from the centre, three hairline rings that can be
marked); a plumb line beside a tilted wall section (the wall can tilt over time); a grain sack and a grain jar; a
juniper beam; arrowheads; a palace "machine" diagram helper (gears labelled grain, bronze, scribes that can turn and
then stop/break).
Ships (in props_ba.py): a Late Bronze Age merchant ship (Uluburun type, sail and steering oar), a warship with a bird-
head prow (the Sea Peoples' type, as on the reliefs), an Egyptian warship (lion-head prow), and a grain ship; each can
sail (gentle bob and wake), and ships can close and collide (abstract, wide).

Figures (cast_ba.py), small and in the house figure style of films/bronze/src/cast.py and figs*.py, with natural arms
(NEVER a stiff right-angle elbow), walk cycles and a few poses each: Egyptian soldiers/archers and a pharaoh in a
chariot as profile relief figures (to use both on the wall and as live figures); Sea Peoples as silhouettes with
feathered crowns or horned helmets, round shields, long swords (warriors, sailors, and families: women, children, an
old man walking beside ox-carts); a Mycenaean scribe pressing a stylus into a tablet; Hittite figures in profile
(tall caps); harbour porters carrying jars and ingots; a column of refugees with carts leaving a gate; rowers (six to
ten at oars). No faces for named kings; no bodies; falls are silhouettes, wide.

demo_props_ba.py and demo_cast_ba.py: sheets of every prop (still + the animated ones as strips), every ship (sailing
strip, collision strip), every figure (poses, a walk-cycle strip, groups, figures beside a cart and a ship for scale).
Exhibit tags are built by another run (board.py): leave a clear anchor point on each exhibit prop (returned) where a tag
can be tied on.
