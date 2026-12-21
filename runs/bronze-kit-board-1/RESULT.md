# bronze-kit-board-1

Model: opus. Cost: $4.83. Turns: 53. Error: false (success).

I've built the case board and the cards, and rendered and checked all nine contact sheets. A busy frame (four cards, six threads, the stamp, a moving camera) renders in 0.6–0.95 s, inside the 1.2 s budget.

**New files**
- **`films/bronze/src/board.py`**, with the API in its docstring:
  - **The board:** a cork board with a paper map of the eastern Mediterranean that inks itself. The paper can take the chapter grounds stone, earth, straw and clay; "cork" is the bare board with no map.
  - **Pins:** six brass scene pins, each with a burn mark and a paper label slip, and a blue (lapis) pin for Egypt.
  - **Suspect cards:** the four cards with their ink objects (bird-head prow, cracked lintel, dry ear of grain, rope knot).
  - **Thread:** four suspect colours, about 9 px thick with a visible twist. It runs with a gentle sag, can be dotted, can be cut so both halves fall slack, and re-strings into a closed loop between the cards for the verdict.
  - **Tags, stamp, emptying:** exhibit tags A–L, pinned or tied on with string; the red AUDITED stamp that thumps down; the board emptying to the Troy pin.
  - **Cameras:** full board, push into a pin, a card or a thread.
  - **Map overlays:** trade routes to Uluburun, fault lines lighting in turn, the green-to-straw rain wash, and the grain route from the Nile to Ura.
  - **Cards:** the "FILE 1…7" case-folder chapter cards, the title card, quote card, name card and end card.
- **`films/bronze/src/geo_emed.py`:** Natural Earth 1:10m coastline, clipped to the region and simplified.
- **`films/bronze/src/demo_board.py`:** writes the sheets to `films/bronze/kit/board_*.jpg`: states, closeups, cards, overlays, and strips of the thread running, the cut, the stamp, the tags and the map inking. Each is under 400 KB.

**What chapter builders need to know**
- **Use `board.BoardShot`, not a plain `myth.Shot`.** The cork, coloured thread, pins, tags and stamp are drawn by the board module after the ink engine, so an ordinary shot won't show them. `BoardShot` is a drop-in replacement; `board.enable_colour_in_myth()` makes every shot draw them instead.
- **The engine's accent colour is still Pompeii's ember orange.** The film needs verdigris, and I wasn't allowed to edit `ink2.py`. The film must set `ink2.RED` to verdigris (62, 138, 120); the demo already does this.
- **Thread can hide label text.** A thread crossing a pin's label slip covers some letters; each label's position can be moved in the `PINS` table.
- **The six-thread limit is up to the shots.** The module doesn't cap how many threads are on screen.

**Still weak**
- **The quote is from memory.** The Breasted 1906 line on the demo quote card isn't checked; check the wording against the source before it goes in the film.
- **Nothing on the board tilts except tags and the stamp.** The engine can't rotate lettering, so cards and the map sit square.
- **The grain card is the weakest drawing.**
- **The trade-route arrows bunch up a little at the wreck.**
- **The clean paper map leaves empty bands down both sides of the card frame.**

The next step is to build one real chapter shot with `BoardShot` and the final word timings.

RESULT.md is written in the repo root.

RUN COMPLETE
