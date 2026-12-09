# The prompt behind `apple_sorter.py`

Used in Section 8 with GitHub Copilot in VS Code (agent mode), in a project folder that has the LEGO guide from
[`../ai-instructions`](../ai-instructions) and an active `venv`. Any assistant that has the guide should give a similar program.

The build is the apple sorter from the LEGO Education lesson
[Count and Crunch](https://teach.legoeducation.com/en-us/computer-science/lesson/count-and-crunch) (K-2, lesson A127;
[building instructions, PDF](https://teach.legoeducation.com/assets/contentstack/A127_BI.pdf)).

## The prompt
```text
Program the "Count and Crunch" apple sorter in Python, with my LEGO Education Single Motor and Color Sensor.
- Apples are LEGO bricks that roll down a ramp, one at a time, into a tray in front of the Color Sensor.
  The tray is on the Single Motor. One full turn counterclockwise tips the apple out to the left;
  one full turn clockwise tips it out to the right. Either way the tray ends up back where it started.
- Red and yellow apples go left; green and blue apples go right. Ignore other colors and "no color".
- When a new apple arrives: set the motor's light to its color, beep, tip it out, and log it.
- Use a callback so no apple is missed.
- Run for 60 seconds. Then save a CSV log (time, color, side), print some statistics (count and
  percent per color, apples per minute, average time between apples), and show two charts:
  the running total of each color over time, and a histogram of the time between apples.
  Use the LEGO colors.
- Keep it in one file that a student can read, with comments.
```

## Why this prompt works
- **Names the hardware** and how it's built (the tray, which way each turn tips, where the tray ends up).
- **Describes behavior, not code**: what should happen, and what to ignore.
- **Asks for the tricky parts by name** (a callback, a CSV, statistics, two specific charts), so you can check them.
- **Asks for charts the Coding Canvas doesn't make.** It already draws bar and pie charts; running totals over time and a
  histogram of waiting times show what Python adds.
- **Says who will read it** ("a student"), which keeps the code simple.

## Review it before you run it (two minutes)
Check the AI's program for these; they are the most common mistakes:
- [ ] **Both devices are checked** after connecting: `if not (tray.connected and eye.connected):` (with parentheses).
- [ ] **No motor, light or beep commands inside the callback.** The callback only records; the main loop acts.
- [ ] **One apple is counted once.** While the tray turns, the sensor sees the tray and the falling apple. Does the program
  ignore what it saw during the turn? If not, ask: *"Don't count anything the sensor sees while the tray is turning."*
- [ ] **Cleanup in `finally:`**: stop the motor and disconnect, so Ctrl+C leaves nothing running.
- [ ] **Every `le.` name exists** in the guide (`AGENTS.md`). Invented names are the classic AI mistake.
- [ ] **Packages**: only `legoeducation` and `matplotlib` (plus Python's built-in modules like `csv`, `queue`, `statistics`, `time`).
- [ ] **You can explain each part** out loud. If not, ask the assistant: *"Explain lines 60 to 80 to a student."*

## Then make it yours
- *"Count apples in 10-second windows and plot how the sorting speed changes."*
- *"Make purple apples go left too, and add them to the charts."*
- *"Use the Controller's left lever to pause and resume sorting."*
