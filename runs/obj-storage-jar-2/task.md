Write one Blender 5 Python script (bpy) that builds ONE object and nothing else: a large handmade clay storage jar.

Shape: 95 cm high, 58 cm across at the shoulder, a narrow foot 24 cm across, short neck, thick rolled rim 30 cm across, inside visible and dark. Four small loop handles on the shoulder, each joined softly to the wall. Two raised bands, one under the shoulder and one low on the belly, pressed by thumb into a rope pattern, every press a little different. Coil-built: very soft horizontal unevenness, the axis leaning by a degree, wall 2 cm thick. A small chip in the rim.
Budget: 40,000 to 120,000 faces.
Material: matt red-brown to buff fired clay, paler dust on the shoulder, darker damp foot, a few soft fire clouds, thin old drip marks from the rim, fine grit.

Rules: real scale in metres, origin on the floor under the middle, Z up, front towards -Y. Handmade look: softly uneven, nothing perfectly round or straight, no scattered pits, no even noise. Real geometry for everything thicker than 2 mm, bump only for finer grain. Procedural materials only, one material per kind of matter, natural muted colours, not orange, not glossy. No image files, no downloads.
The script must be fully self-contained, deterministic (fixed seeds) and finish in under 3 minutes. Interface: `python3 object.py --out FILE.blend` saves a file that holds only the object's meshes and materials (no camera, light, floor). With `--still FILE.png` it also draws one 960 x 540 Cycles still on the CPU (48 samples, denoised), and with `--close FILE.png` a close view: the object on plain pale ground in front of a plain clay wall, warm low sun from the left, soft sky fill.
Work order: build, draw the still, look at it critically as if it were a photo in a museum book, fix what looks computer-made, draw again. At most three rounds, then stop.
Deliver in the working folder: object.py, still.png, still2.png (the close view), and in your final answer: names of the mesh objects, face count, seconds to build, what still looks wrong. Do not commit any .blend file.

