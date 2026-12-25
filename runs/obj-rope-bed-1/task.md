Write one Blender 5 Python script (bpy) that builds ONE object and nothing else: an old rope bed.

Shape: 175 cm long, 75 cm wide, 38 cm high. Four round legs, slightly thicker than the poles, tops rounded and worn, feet a little uneven. The frame is four round poles, 6 to 7 cm thick, pegged into the legs. Over the frame a diamond net of thin twisted cord, about 5 to 6 mm thick, spacing about 5 cm, every cord wrapped round the frame poles (the wraps are visible side by side all along the poles), the net sagging about 3 cm in the middle. A few cords slightly loose, one loose end hanging.
Material: grey-brown weathered wood with long grain, fine cracks along the grain, worn paler on the edges; pale straw-coloured cord with visible twist. Natural colours, not orange, not glossy.

Rules: real scale in metres, origin on the floor under the middle, Z up, long side along X. Handmade look: poles softly bent and never perfectly round, no machine-straight edges, no scattered pits, no even noise. Real geometry for everything thicker than 2 mm, bump only for grain and twist. 40,000 to 150,000 faces in all. Procedural materials only, one material for wood and one for cord, no image files, no downloads.
The script must be fully self-contained, deterministic (fixed seeds) and finish in under 2 minutes. Interface: `python3 object.py --out FILE.blend` saves a file that holds only the object's meshes and materials (no camera, light, floor), joined into one mesh object named `rope_bed`. With `--still FILE.png` it also draws one 960 x 540 Cycles still on the CPU (48 samples, denoised): the bed standing on its long side leaning against a plain clay wall on a plain floor, warm low light from the left, soft sky fill.

Work order: build, draw the still, look at it critically as if it were a photo in a museum book, fix what looks computer-made (too regular net, straight poles, flat wood, floating cords), draw again. At most three rounds. Then stop.
Deliver in the working folder: object.py, still.png, still2.png (a close view of one corner, cords round pole and leg), and in your final answer: face count, seconds to build, what still looks wrong. Do not commit any .blend file.

