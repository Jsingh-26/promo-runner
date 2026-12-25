# obj-storage-jar-2

Model: claude-opus-5-6. Cost: $0.88. Turns: 16. Error: false (success).

The jar is built, and `object.py`, `still.png` and `still2.png` (the close view) are in the working folder. I used all three rounds, so the faults listed below are still there. No `.blend` file is in the folder.

- **Mesh objects:** one, `ClayStorageJar`, with one material, `FiredClay`. The saved file has no camera, light, floor or images.
- **Face count:** 113,680, as one closed surface with the handles growing out of the wall.
- **Time:** 2.1 seconds to build, or 117 seconds with both pictures on 4 CPU cores. Two separate builds gave identical geometry.

| Measured | Size |
|---|---|
| Height | 95.0 cm |
| Shoulder | about 58.2 cm |
| Foot | about 24.5 cm |
| Rim | about 29.8 cm |

**What I fixed between rounds**
- **Round 1 to 2:** I reframed the picture, browned the clay and made the handles thicker. I also deepened the thumb presses, varied the drips and gave the chip a rougher break.
- **Round 2 to 3:** I brought the face count under the limit, narrowed the upper band and smoothed its jagged ridges. I also cut the chip deeper.

**What still looks wrong**
- **Upper rope band:** the last smoothing went too far. At the front the thumb presses are faint, and it looks more like a wavy ridge than a rope.
- **Handles:** they are rather smooth and alike, and the lower joints end in a slightly hard, redder edge.
- **Drips and grit:** the drips are few and faint, and the grit hardly shows at this picture size.
- **Chip:** it is small and easy to miss in the whole view.
- **Surface:** the colour patches look a little cloudy and soft up close.

The first thing to change would be the upper band: one smoothing pass instead of two, and slightly more height. The exact edit is in `RESULT.md`.

RUN COMPLETE


---

# Clay storage jar: result

Built in three rounds (build, look, fix), then stopped as asked.

**Files created:** `object.py`, `still.png` (whole jar), `still2.png` (close view), this file. No .blend is included.

**Checked in the saved file**
- One mesh object, `ClayStorageJar`, with one material, `FiredClay`. No camera, light, world or image.
- 113,680 faces, closed surface with no open edges. The handles grow out of the wall.
- 0.95 m high, about 0.582 m across at the shoulder, foot about 0.245 m, rim about 0.298 m. Handles stick out further (0.59 m overall).
- Build 2.1 s; build plus both pictures 117 s on 4 CPU cores. Two builds gave identical geometry.

**Choices made:** Blender 5.3.1 was used. The rope bands sit at about 0.51 m and 0.23 m. The render stops early on clean pixels (at most 48 samples).

**Still looks wrong**
- The last smoothing went too far on the upper band: at the front the thumb presses are faint and read more as a wavy ridge than a rope.
- The handles are smooth and alike, and the lower roots end in a slightly hard, redder edge.
- The drips are few and faint. The grit hardly shows at this picture size.
- The chip is small and easy to miss in the whole view.
- Surface patches look a little cloudy and soft up close.

**Next step:** in `object.py`, `build()`, change `for _ in range(2)` ("thumbs leave no crisp edges") to `range(1)`, raise the upper band's `h` from .0152 to about .017, and draw again.
