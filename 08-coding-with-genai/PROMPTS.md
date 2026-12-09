# Prompts for coding LEGO Education hardware with AI

Copy, paste, and change the parts in [brackets]. These work best when your assistant has the LEGO guide
(see [`ai-instructions`](ai-instructions)).

## A recipe for build prompts
1. **Hardware**: which devices, Connection Card colors and serials if you use them, how they're built.
2. **Behavior**: what should happen, step by step, including what to ignore and when to stop.
3. **Output**: printouts, a graph, a CSV file.
4. **Reader**: "for a [grade 8] student", "with comments", "one file".

## Build
- *Write a program for my Single Motor ([green] card, serial [0101]) that turns 90 degrees, waits a second, and turns back, 5 times.*
- *When the Color Sensor sees green, drive the Double Motor car forward; on red, stop. Run until I press Ctrl+C.*
- *Make the Controller's two levers drive the Double Motor like a tank, with a small dead zone around 0.*
- *Record the Color Sensor's reflection for 10 seconds while I move it over black and white paper, then plot it with the mean and a threshold line.*
- *Make a reaction-time game: the motor light turns a random color, and I tap the Double Motor as fast as I can. Show my average time.*
- *Build a small window (tkinter) with buttons that drive the Double Motor car and a label showing the battery level.*

## Understand
- *Explain this program line by line for a student who knows loops but not functions.*
- *What does `blocking=False` do here, and what would change without it?*
- *Draw a diagram (as text) of what happens between my program and the hardware when I call `connect()`.*

## Debug
- *I ran this and got the error below. Explain what it means in plain words, then suggest the smallest fix.* (Paste the **whole** error.)
- *The motor doesn't move and there's no error. Give me three things to check, most likely first.*
- *This works once, then fails the second time I run it. Why might that be?*

## Tutor mode (good for students)
- *Don't write the code for me. Give me a hint for the next step.*
- *Ask me three questions that would help me find the bug myself.*
- *Check my code against the LEGO guide and list the problems, but don't fix them.*

## For teachers
- *Turn this program into a starter file for students: keep the structure, replace the main logic with TODO comments.*
- *Write three challenge extensions for this program, from easy to hard.*
- *Make a short checklist students can use to review AI-written LEGO code.*
- *Write five quiz questions about what this program does, with answers.*
