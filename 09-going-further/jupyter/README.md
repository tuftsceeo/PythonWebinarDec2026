# Teaching with Jupyter notebooks

`single_motor_lesson.ipynb` is a short example lesson for the Single Motor. It shows what a notebook can do in a classroom:
explanation text, "try me" code cells, a fill-in-the-blank function, a check cell that tests the student's answer **using the motor's own sensor**,
and a graph drawn right inside the notebook. Any Single Motor build works, for example the toucan from
[Twirling Toucan](https://teach.legoeducation.com/en-us/computer-science/lesson/twirling-toucan) (K-2, lesson A128; [building instructions, PDF](https://teach.legoeducation.com/assets/contentstack/A128_BI.pdf)).

## Open it in VS Code
1. Install the **Jupyter** extension (by Microsoft).
2. In your project's virtual environment: `pip install ipykernel matplotlib`
3. Open `single_motor_lesson.ipynb`, click **Select Kernel** (top right), and choose your `venv`.
4. Run cells one at a time with **Shift+Enter**, top to bottom.

## Tips for notebooks with hardware
- The connection stays open between cells. Re-running the `connect()` cell when already connected does nothing (that's fine).
- Always run the **disconnect** cell at the end. **Restart** the kernel to reset everything (it also disconnects).
- Running cells out of order is the #1 source of confusion. "Restart and Run All" gives a clean start.

## For teachers
- Solution to the fill-in-the-blank: `singlemotor.motor_run_for_degrees(360 * turns)`
- Notebooks are easy to share (email, LMS, GitHub). Make a copy, clear the outputs, and add your own exercises.
