# obj-small-boat-1

Model: claude-opus-5-6. Cost: $1.23. Turns: 16. Error: false (success).

The boat is built and both stills are drawn. I used all three rounds and stopped there. The main thing still wrong is that the rope coil is almost hidden in the close view.

**Mesh objects (9):** `boat_planks`, `boat_caulking`, `boat_keel` (includes the bow and stern posts), `boat_gunwale`, `boat_ribs`, `boat_seats`, `boat_pegs`, `boat_oars`, `boat_rope`

**Materials (3):** `weathered_wood`, `pitch_caulking`, `grass_rope`

**Face count:** 139,053

**Seconds to build:** about 11 s when run alone. With both stills it took about 90 s while another render was running.

**Size as it lies:** 1.34 × 5.63 × 1.11 m, with the lowest point at z = 0. I reopened the saved file, and it holds only these meshes and materials: no camera, light, floor or images.

**Changed between rounds:**
- Calmed the wood grain and made the seams clearer.
- Raised the tar line.
- Straightened a bent oar.
- Moved the rope coil further into the bow.

**Added beyond your list:** tar in the seams, and a thin rail inside each side that carries the seats.

**What still looks wrong:**
- **Rope coil:** the near gunwale almost hides it in `still2.png`, and it isn't visible in `still.png`. In a separate test view it looked right.
- **Close view:** the camera looks down steeply, so little of the clay wall shows.
- **Tar, salt and sand:** they look weak in both stills because they sit low on the hull, turned away from the camera.
- **Contact with the ground:** the boat rests on a short stretch of keel, so its ends look slightly lifted on a flat floor. Sinking it 2–3 cm into sand should fix this.
- **Bow:** the planks narrow so evenly that they look a little like fluting, and the grain on the bow post is blotchy.
- **Ribs:** they are too even and look a bit like bent tube.

The next step is to move the `--close` camera in `main()` so it looks from the bow over the lower side, then redraw. `object.py`, `still.png`, `still2.png` and `RESULT.md` are in the working folder, with no `.blend` file.

RUN COMPLETE


---

# Aegean rowing boat
Built with one script in Blender 5.3.1, over three draw-and-fix rounds (the limit).

Files created: `object.py`, `still.png` (whole boat), `still2.png` (close view), `RESULT.md`. No .blend is left in the folder.

Run: `python3 object.py --out FILE.blend [--still FILE.png] [--close FILE.png]`

- Objects: boat_planks, boat_caulking, boat_keel (with stem and stern post), boat_gunwale, boat_ribs, boat_seats, boat_pegs, boat_oars, boat_rope
- Materials: weathered_wood, pitch_caulking, grass_rope (procedural, no images)
- Faces: 139,053. Size as it lies: 1.34 x 5.63 x 1.11 m, lowest point at z = 0
- Time: about 11 s to build when run alone, 18 s with another job running; about 90 s with both stills
- Checked: the saved file holds only these 9 meshes and 3 materials

My choices: tar in the seams, and a thin rail inside each side that carries the seats.

Still wrong:
- The rope coil is almost hidden by the near gunwale in still2.png and not visible in still.png.
- still2.png looks down steeply, so little of the clay wall shows.
- Tar, salt and sand are weak in the stills: they sit low on the hull, turned away from the camera.
- The boat rests on a short stretch of keel; on flat ground the ends look a bit lifted. Sink it 2-3 cm into the sand.
- Planks narrow evenly to the bow and look a little like fluting; the bow post grain is blotchy.
- Ribs are very even, a bit like bent tube.

Next step: in `main()`, change the `--close` camera to look from the bow over the lower side, then redraw.
