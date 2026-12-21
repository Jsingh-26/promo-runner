# Task: write chapter modules ch0.py, ch7.py and chend.py for film 3 (Isis and Osiris), in films/osiris/src/
Read `films/osiris/plan/chapter-brief.md` first and follow it exactly: it is your full brief.
Your modules:
- `ch0.py`: p1-p6 (cold open + "what this film does"), starts at 0.0 with the opening frame of design section 6; no card.
  Includes the empty register's first two-second appearance (p2), the story timeline card (p4), the history timeline (p5)
  and the first source tag being named (p6).
- `ch7.py`: p79-p82 ("What was left out"), no card, first shot at about TM.ps(79) - 0.25; ends on the empty register with
  the blue wedjat eye beneath it (p82).
- `chend.py`: the end card after p82 (see design section 6 and film 2's src/ragnarok_ref/chend.py for how it hooks in).
The other chapter modules (ch1-ch6) are being written by others at the same time; if they are missing when you run
still.py, test your modules alone (still.py --shots ch0 etc.; if myth.py needs every module to exist, create a stub for each
missing chN.py that returns [] ONLY in /tmp, by running from a copy of src in /tmp, never in the repo).
Narration: `scripts/myths-osiris-pN.txt` (82 parts). Voice timings may not be in yet: TM estimates them; follow TM.
pip install numpy pillow if missing.
