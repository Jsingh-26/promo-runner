Write one Blender 5 Python script (bpy) that builds ONE object and nothing else: a small ancient Aegean rowing boat, drawn up on a beach.

Shape: 5.6 m long, 1.35 m wide, 55 cm deep amidships. A slender crescent: both ends rise in one smooth curve, the bow to a slim point about 1.1 m above the ground, the stern a little lower and blunter. A plank hull (planks about 14 cm wide, edge to edge, no overlaps, seams and wooden pegs just visible), a gunwale strip along the top, a low keel, 9 light ribs inside, 3 plank seats. It lies leaning about 8 degrees on one side as on sand. Two oars inside, 2.6 m, narrow blades, and a coil of grass rope at the bow. No mast, no sail, no metal, no painted signs.
Budget: 60,000 to 150,000 faces.
Material: dark weathered grey-brown wood with long grain, tar-dark below the waterline, worn pale along the gunwale and the keel, a little dried salt and sand low on the hull.

Rules: real scale in metres, origin on the floor under the middle, Z up, front towards -Y. Handmade look: softly uneven, nothing perfectly round or straight, no scattered pits, no even noise. Real geometry for everything thicker than 2 mm, bump only for finer grain. Procedural materials only, one material per kind of matter, natural muted colours, not orange, not glossy. No image files, no downloads.
The script must be fully self-contained, deterministic (fixed seeds) and finish in under 3 minutes. Interface: `python3 object.py --out FILE.blend` saves a file that holds only the object's meshes and materials (no camera, light, floor). With `--still FILE.png` it also draws one 960 x 540 Cycles still on the CPU (48 samples, denoised), and with `--close FILE.png` a close view: the object on plain pale ground in front of a plain clay wall, warm low sun from the left, soft sky fill.
Work order: build, draw the still, look at it critically as if it were a photo in a museum book, fix what looks computer-made, draw again. At most three rounds, then stop.
Deliver in the working folder: object.py, still.png, still2.png (the close view), and in your final answer: names of the mesh objects, face count, seconds to build, what still looks wrong. Do not commit any .blend file.

