# obj-rope-bed-1

Model: claude-opus-5-6. Cost: $1.27. Turns: 14. Error: false (success).

The rope bed script works, and both stills are drawn. I stopped after three rounds of build, draw and fix, as you asked.

- **Face count:** 141,829 (23,485 wood, 118,344 cord).
- **Time:** the bed builds in about 1.1 seconds. Drawing `still.png` adds about 50 seconds on 4 CPU cores, and both stills together took 111 seconds.
- **Checked:** the saved file holds only `rope_bed` and its two materials. Two builds gave identical shapes. The wood measures exactly 175 × 75 × 38 cm, with the lowest foot on the floor.

**Fixed between rounds:** I made the poles bend more, added slack cords and uneven gaps between the wraps, and gave the wood sharper grain and cracks. The feet now show growth rings instead of scribbled lines.

**What still looks wrong**
- **Size with cord:** the short poles bow outwards, so the wraps stick out up to 8 mm past the 175 cm length and 6 mm past the 75 cm width.
- **Loose end:** it is hard to spot against the net in `still.png`. In the saved file it is slightly too long: it just touches the floor and swings about 7 cm out from the side.
- **Feet:** the cracks still spread a little like a star.
- **Cords:** the wraps are very neat and evenly clean; a real old bed would have more dirt and broken fibres.
- **Net sag:** it hardly shows in `still.png`, because the bed is seen almost face-on.

**My choices**
- The bed leans with its sleeping side to the wall and its feet towards the viewer, because it would tip over the other way round.
- For the stills only, the loose end is rebuilt so that it hangs straight down in the leaning pose.
- I added a `--close FILE.png` option, which draws the corner view.

The first two faults need only small changes, listed in `RESULT.md`, and then both stills redrawn. No `.blend` file is in the folder.

RUN COMPLETE


---

# Rope bed

`object.py` builds one mesh object, `rope_bed`, with two procedural materials. Three build / draw / fix rounds were done, then stopped as asked.

- Faces: 141,829 (23,485 wood, 118,344 cord)
- Build: about 1.1 s. `--still` adds about 50 s on 4 CPU cores
- Checked: the .blend holds only the mesh and 2 materials; two builds give identical vertices; wood measures 1.750 x 0.750 x 0.380 m with its lowest foot at z = 0

## Files
- `object.py`: `python3 object.py --out FILE.blend [--still FILE.png] [--close FILE.png]` (`--close` is an extra, for the corner view)
- `still.png`: whole bed against the wall
- `still2.png`: close view of one corner

## Choices
- The bed leans with its face to the wall and its feet towards the viewer, because that pose would really stand.
- In the stills the loose end is rebuilt so it hangs down in the leaning pose. The saved file has it hanging for a bed on its feet.

## Not finished / still wrong
- The short poles bow outwards, so the cord wraps stick out up to 8 mm past the 175 cm (6 mm past the 75 cm width).
- The loose end just reaches the floor (0.02 mm below z = 0) and swings about 7 cm out from the side. It is hard to spot in `still.png`.
- The checks on the feet are still a little star-like, and the wraps are very neat and all equally clean.

Next step: in `Pole.__init__` make `self.b[0]` positive for `kind == "pole"` (bows the poles inwards), shorten `.27` to `.22` in `tail()`, then redraw both stills.
