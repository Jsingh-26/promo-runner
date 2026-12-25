# One object: a painted clay jug, as a Blender Python script

Write ONE Python script, `jug.py`, for Blender 5 (`bpy` 5.3.1 is installed; run it with `python jug.py`). It builds ONE object and nothing else: a Bronze Age table jug of the kind archaeologists call a nippled ewer (beaked jug, Cyclades, about 1600 BC). Known examples come from Akrotiri on Thera; one is no. 877 in the National Archaeological Museum, Athens. It will stand on a window sill in a calm, realistic 3D scene and be seen close up, about 70 cm from the camera, in low warm light.

## Shape
- 24 cm high to the tip of the spout, belly 16 cm wide at its widest, a flat foot 7 cm wide.
- Round belly, widest a little above the middle, narrowing to a short neck about 5 cm wide.
- The neck leans slightly back and opens into a BEAK spout: the lip is pinched at the sides, cut away at the back and rises at the front to a point, like a bird's open beak. The spout is a hollow open channel; one can look down into the jug.
- One handle at the back, a thick round strap from the rim or neck to the shoulder. It grows out of the clay at both ends, with no gap and nothing poking through to the inside.
- Two small clay breasts (knobs, about 1.5 cm wide) side by side high on the front of the belly.
- The wall is about 5 mm thick at the lip.

## Surface
- Pale cream to buff clay, dark brown matt paint, a little dull red.
- Painted by hand: a painted eye on each side of the spout, a ring of dots round each breast, thin uneven bands round the neck and above the foot, and on the belly a loose row of upright reeds with narrow leaves. Brush lines vary in width and strength; some paint is thin or worn.
- Handmade and used: slightly uneven outline, faint turning or smoothing marks, a few small chips at the lip and foot, a little dust low down. No machine-perfect symmetry, no scattered pits, no even noise all over.

## Limits
- Real size in metres. Origin on the floor under the middle of the foot, Z up, spout towards -Y.
- 20,000 to 80,000 faces after all modifiers are applied. One mesh object named `jug`, or a few joined under that name.
- Everything is made by the script: no downloaded models, no downloaded pictures. The paint may be procedural or drawn by the script into an image that is packed into the file.
- `python jug.py --out FILE.blend` saves only the object with its materials: no camera, no light, no floor. It finishes in under 3 minutes on 4 processors.

## Checking your work
You may draw test pictures with Cycles on the processor (at most 960 x 960, at most 48 samples) and look at them. At most FOUR test pictures in all, sheets included. Improve the script between them as you see fit, then stop. Nobody will correct it after you.

## Hand in, in the current folder
`jug.py`, `jug.blend` made by its final version, and `RESULT.md` (five lines at most: the real face count, how many test pictures you drew, whether the first full version of the script ran without an error, anything that does not match this brief). Do not hand in test pictures.
