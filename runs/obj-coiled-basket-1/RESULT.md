# obj-coiled-basket-1

Model: claude-opus-5-6. Cost: $0.78. Turns: 16. Error: false (success).

The basket is finished: `object.py` builds it as one object, and I used all three rounds of drawing and fixing.

- **Mesh object:** there is only one, `CoiledStrawBasket`, with one procedural material, `DryStraw`.
- **Face count:** 182,968. That includes 2,318 separately modelled stitches on 27.0 m of spiral coil.
- **Seconds to build:** 0.6 s including saving the file. The still took about 40 s and the close view about 49 s, drawn at the same time on 4 cores.
- **Size:** the basket body is 34.1 × 33.5 × 26.5 cm. With handles and loose straw ends it is 36.5 × 35.4 × 31.6 cm.
- **Checks:** the saved file holds only the mesh and its material, with no images, camera or light. Two separate builds gave identical vertices.

**What still looks wrong**
- The handles are too even and rope-like, and their feet meet the rim too neatly.
- The stitches are all in good order; an old basket would have some broken, frayed or slack runs.
- The dirt at the foot is a soft stain, with no caked dirt or worn-through straw.
- The loose straws are plain thin stalks, without split or hollow ends.
- I never drew the underside, so I haven't judged it.

**Choices I made**
- I took 34 × 26 cm as the basket body, so the handles rise about 5 cm above that.
- Both pictures use the same setting: pale ground, clay wall, low warm sun from the left.
- Drawing may stop before 48 samples on parts of the picture that are already clean.

`object.py`, `still.png`, `still2.png` and `RESULT.md` are in the working folder. There is no .blend file there, and nothing was committed.

RUN COMPLETE


---

# Coiled straw basket

**Done:** `object.py` builds one mesh object, `CoiledStrawBasket`, with one procedural material, `DryStraw`. Three rounds of build, look and fix were used.

- 182,968 faces, 2,318 modelled stitches, 27.0 m of spiral coil.
- Build and save: 0.6 s. Pictures: about 40 s (still) and 49 s (close), two drawn at once on 4 cores.
- Basket body 34.1 x 33.5 x 26.5 cm. With handles and loose straw ends: 36.5 x 35.4 x 31.6 cm.
- Checked: the saved .blend holds only the mesh and its material, no images. Two builds gave identical vertices.

**Files created:** `object.py`, `still.png`, `still2.png` (close view), `RESULT.md`. No .blend is in the folder.

**Choices made**
- 34 x 26 cm is the basket body; the handles rise about 5 cm above it.
- Both pictures use the same ground, clay wall, low left sun and sky fill.
- Cycles may stop before 48 samples on pixels that are already clean (threshold 0.03).

**Still looks wrong**
- Handles are too even and rope-like, and their feet meet the rim too neatly.
- Stitches are all in good order: no broken, frayed or slack runs.
- Dirt at the foot is a soft stain, with no caked dirt or worn-through straw.
- Loose straws are plain thin stalks, without split or hollow ends.
- The underside was not drawn or judged.

**Unfinished:** nothing in the brief. Next step, if wanted: lash the handle feet more roughly in `handle_path`.
