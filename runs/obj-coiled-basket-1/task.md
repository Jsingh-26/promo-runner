Write one Blender 5 Python script (bpy) that builds ONE object and nothing else: a coiled straw basket.

Shape: 34 cm across, 26 cm high, a little wider in the middle than at the foot, round but softly pressed out of shape. Built of coils of bundled straw 11 to 12 mm thick laid in one rising spiral, every wrapping stitch over the coil modelled (about 6 mm wide, slanted, slightly different each time), some straw ends sticking out. Two small loop handles of the same coil at the rim, the rim itself bent on one side. Inside visible.
Budget: 80,000 to 200,000 faces.
Material: dry straw, dull yellow-grey, darker and dirtier at the foot, small colour differences stitch to stitch.

Rules: real scale in metres, origin on the floor under the middle, Z up, front towards -Y. Handmade look: softly uneven, nothing perfectly round or straight, no scattered pits, no even noise. Real geometry for everything thicker than 2 mm, bump only for finer grain. Procedural materials only, one material per kind of matter, natural muted colours, not orange, not glossy. No image files, no downloads.
The script must be fully self-contained, deterministic (fixed seeds) and finish in under 3 minutes. Interface: `python3 object.py --out FILE.blend` saves a file that holds only the object's meshes and materials (no camera, light, floor). With `--still FILE.png` it also draws one 960 x 540 Cycles still on the CPU (48 samples, denoised), and with `--close FILE.png` a close view: the object on plain pale ground in front of a plain clay wall, warm low sun from the left, soft sky fill.
Work order: build, draw the still, look at it critically as if it were a photo in a museum book, fix what looks computer-made, draw again. At most three rounds, then stop.
Deliver in the working folder: object.py, still.png, still2.png (the close view), and in your final answer: names of the mesh objects, face count, seconds to build, what still looks wrong. Do not commit any .blend file.

