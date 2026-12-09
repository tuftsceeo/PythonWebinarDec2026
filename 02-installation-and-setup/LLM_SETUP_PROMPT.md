# Ask an AI assistant to guide your setup

Copy everything in the box below into ChatGPT, Claude, Gemini, or GitHub Copilot Chat.
Fill in the two blanks first. The assistant will walk you through setup **one step at a time** and wait for you after each step.

```text
I'm a teacher setting up my computer to control LEGO Education hardware (Single Motor,
Double Motor, Color Sensor, Controller) with Python, using the official "legoeducation"
package from PyPI (https://pypi.org/project/legoeducation/).

My computer: ______  (for example: "Windows 11 school laptop" or "MacBook, macOS 15")
What I already have installed: ______  (for example: "nothing yet" or "VS Code and Python 3.12")

Please be my step-by-step setup guide:
1. Give me ONE step at a time, with the exact thing to click or type, then STOP and wait
   for me to tell you what happened (I will paste any output or error messages).
2. Cover: installing VS Code and Python 3.11 or newer, the Python and Pylance extensions,
   creating a project folder, creating and activating a virtual environment named "venv",
   selecting it as the interpreter in VS Code, running "pip install legoeducation", and
   checking it worked with:  python -c "import legoeducation as le; print(le.__version__)"
3. Use the commands that match MY operating system and terminal.
4. If something fails, ask me clarifying questions before suggesting fixes, and explain
   in plain language what each fix does.
5. Do not suggest installing anything with administrator rights or "sudo" unless there
   is no alternative, and tell me why if you do.

Start by asking me any questions you need, then give me step 1.
