# Introducing Python for LEGO® Education Computer Science & AI

Companion materials for the webinar **"Introducing Python for LEGO® Education Computer Science & AI"** by **Ethan Danahy**
from the **Tufts Center for Engineering Education and Outreach (CEEO)**, presented **December 9, 2026**.

A walkthrough of the new LEGO Education Python package: installing it on your computer, programming in Python, and controlling
the **Single Motor, Double Motor, Color Sensor and Controller** from the LEGO® Education Computer Science & AI kits with the official
[`legoeducation`](https://pypi.org/project/legoeducation/) package. The same devices from the **LEGO® Education Science** kits work too.

[![Watch the webinar on YouTube](https://img.youtube.com/vi/JUxPCn7DPGs/maxresdefault.jpg)](https://youtu.be/JUxPCn7DPGs)

> 📺 **[Watch the recording on YouTube](https://youtu.be/JUxPCn7DPGs)** (34 minutes, with chapters). The times in the table below
> jump straight to each section.
>
> **Watch now, try later.** The video moves quickly on purpose. Everything it shows (every command, file and explanation) is in
> this repository, section by section, so you can work through it at your own pace.

---

## What you'll learn
- Set up **VS Code**, **Python** and a **virtual environment**, and install `legoeducation` safely
- Connect to the hardware and control it from the Python interpreter, then from programs
- Pick *your* device in a busy classroom with **Connection Cards**
- Combine several devices in one program (sensors controlling motors)
- Collect data and turn it into **statistics and graphs** (numpy, matplotlib), including live graphs
- Use **callbacks** so your program never misses an event, and build a small **state machine**
- Use **AI coding assistants** that know the package, and decide how much AI your students should use
- Go further: controlling robots from a **web page**, teaching with **Jupyter notebooks**, and more

## What you need
- **Hardware:** any of the LEGO Education Single Motor, Double Motor, Color Sensor, Controller (charged, with up-to-date firmware)
- **Computer:** a Mac, Windows or Linux computer (a Raspberry Pi works too) with Bluetooth, where you can install apps.
  **Not with this setup:** Chromebooks, iPads, tablets, phones, or online Python sites.
  [Which computers work?](01-introduction#which-computers-work)
- **Software:** [VS Code](https://code.visualstudio.com) and [Python 3.11 or newer](https://www.python.org/downloads/)
- **Experience:** you've used the hardware before (for example with the LEGO Education Coding Canvas) and written a little Python.
  New to terminals or virtual environments? That's fine; section 2 walks you through them.

*The webinar was recorded on a Mac. Every step works on Windows too and the Windows commands are listed, but some screens will look
different. Linux uses the "macOS / Linux" commands; Linux and Raspberry Pi aren't shown.*

## Quick start
Open a terminal **inside your project folder** (in VS Code: **Terminal > New Terminal**):

| | macOS / Linux | Windows |
|---|---|---|
| 1. Create a virtual environment (once) | `python3 -m venv venv` | `python -m venv venv` |
| 2. Activate it (each new terminal) | `source venv/bin/activate` | `venv\Scripts\activate` |
| 3. Install the packages | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| 4. Check everything | `python 03-checking-installation/check_setup.py --scan` | same |
| 5. Run your first program | `python 04-writing-and-running-code/singlemotor.py` | same |

## What's in this repository
Each folder matches a section of the webinar.

| Folder | What's inside | Video |
|---|---|---|
| [`01-introduction`](01-introduction) | What this is (and isn't), and is it for you? | [0:00](https://youtu.be/JUxPCn7DPGs?t=0) |
| [`02-installation-and-setup`](02-installation-and-setup) | VS Code, Python, virtual environments, installing `legoeducation` safely, troubleshooting | [2:40](https://youtu.be/JUxPCn7DPGs?t=160) |
| [`03-checking-installation`](03-checking-installation) | A "coming back to my project" checklist, `check_setup.py`, your first connection | [7:23](https://youtu.be/JUxPCn7DPGs?t=443) |
| [`04-writing-and-running-code`](04-writing-and-running-code) | Your first programs, Connection Cards, `search()`, **starter files for all four devices** | [11:41](https://youtu.be/JUxPCn7DPGs?t=701) |
| [`05-combining-hardware`](05-combining-hardware) | Several devices in one program: sensors controlling motors | [15:29](https://youtu.be/JUxPCn7DPGs?t=929) |
| [`06-data-part-1`](06-data-part-1) | Collect, analyze and visualize data: statistics, graphs and live graphs with numpy and matplotlib | [19:15](https://youtu.be/JUxPCn7DPGs?t=1155) |
| [`07-data-part-2-callbacks`](07-data-part-2-callbacks) | Callbacks: never miss an event; a state machine | [21:51](https://youtu.be/JUxPCn7DPGs?t=1311) |
| [`08-coding-with-genai`](08-coding-with-genai) | **The LEGO guide for AI assistants**, prompts, a sorting-machine example, teaching with AI | [26:43](https://youtu.be/JUxPCn7DPGs?t=1603) |
| [`09-going-further`](09-going-further) | Web control, a Jupyter lesson, more ideas, and what should come next | [32:13](https://youtu.be/JUxPCn7DPGs?t=1933) |


## Using an AI coding assistant?
There are two kinds of AI instruction files here:
- **To write your own projects:** copy the LEGO guide from [`08-coding-with-genai/ai-instructions`](08-coding-with-genai/ai-instructions)
  into your project folder. It teaches GitHub Copilot, Claude, ChatGPT, Gemini and others the package's functions and rules, and works
  without web search.
- **To explore this repository:** the files at the top level ([`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md),
  [`.github/copilot-instructions.md`](.github/copilot-instructions.md)) hold the same guide plus a map of this repository, so you can
  open the folder in VS Code and ask things like *"explain 07-data-part-2-callbacks/06_state_machine.py"*.

## Official LEGO Education resources
- Python package documentation and examples: https://github.com/LEGO/LEGOEducation
  (PDF version: https://beta.python.legoeducation.com/documentation.pdf)
- The package on PyPI: https://pypi.org/project/legoeducation/
- Update your hardware's firmware: connect it once in the LEGO Education Coding Canvas, https://code.legoeducation.com
- Step-by-step VS Code setup tutorial: [Engineering with Bricks](https://engineeringwithbricks.com/posts/using-lego-education-python-package-with-visual-studio-code-vscode)

## Getting help
- Most setup problems are covered in the [troubleshooting table](02-installation-and-setup#troubleshooting).
- Stuck? Ask an AI assistant: paste the exact error message and say what operating system you use. A ready-made prompt is in
  [`LLM_SETUP_PROMPT.md`](02-installation-and-setup/LLM_SETUP_PROMPT.md).
- Found a mistake in these materials? Please open an issue in this repository.

---

## About
Created by **Ethan Danahy** ("Dr. E"), **Tufts Center for Engineering Education and Outreach (CEEO)**, Tufts University, for the
webinar presented on **December 9, 2026**. The example programs were written for this webinar and follow the structure of the
official LEGO Education examples. Tested with `legoeducation` 1.2.0 and Python 3.14.

**How these materials were made:** Ethan planned the webinar and recorded every demo on real LEGO hardware. The written
materials, example programs and AI guide were drafted with the help of Claude Code (an AI coding assistant from Anthropic),
then reviewed and edited by Ethan. Every program was tested in a hardware simulator, and the ones shown in the video also ran
on real hardware. The AI guide was checked against the installed `legoeducation` package. `apple_sorter.py` in Section 8 was
written by GitHub Copilot on camera. Found a mistake? Please open an issue.

**Acknowledgements:** thanks to LEGO Education for the `legoeducation` package and its documentation, and to the
teachers and students whose questions shaped these materials.

## License
Free to use, share and adapt, including in your classroom, your own materials and your workshops:
- **Code** (`.py` files and notebook code): [MIT License](LICENSE)
- **Everything else** (text, the AI guide, images, diagrams): [Creative Commons Attribution 4.0 (CC BY 4.0)](LICENSE-CC-BY-4.0.txt)

© 2026 Ethan Danahy and the Tufts Center for Engineering Education and Outreach (CEEO).

The `legoeducation` package itself is published by the LEGO Group under its own license (Business Source License 1.1, which permits
non-commercial educational use); see its [PyPI page](https://pypi.org/project/legoeducation/).

### How to credit this work
If you use or adapt these materials, a credit with a link helps others find the originals (and helps us keep making them). For example:

> Based on "Introducing Python for LEGO® Education Computer Science & AI" by Ethan Danahy, Tufts CEEO
> (https://github.com/tuftsceeo/PythonWebinarDec2026), licensed under CC BY 4.0.

We'd love to hear how you used them: open an issue or mention the repository.

## Disclaimer
These materials reflect the author's own views and experience. They are not produced, sponsored, authorized, or endorsed by the
LEGO® Group or LEGO® Education.

**Use at your own risk.** These materials show you how to install software (such as Python, VS Code and Python packages), change
settings, and run code on your own computer and LEGO® hardware. They are shared for educational purposes, "as is", without warranty
of any kind. Every computer is set up a little differently and software changes over time, so steps may not work exactly as shown.
You are responsible for your own computer, files and hardware, and for following your school's or organization's technology
policies. Good habits: back up anything important, read code (including code from an AI assistant) before you run it, and ask your
IT team before installing software on a school-managed computer. Ethan Danahy, the Tufts CEEO and Tufts University are not
responsible for any problems, data loss or damage that may result from using these materials.

LEGO®, the LEGO logo, the Minifigure, LEGO Education, the LEGO Education logo, DUPLO, the SPIKE logo, MINDSTORMS and the MINDSTORMS
logo are trademarks and/or copyrights of the LEGO® Group, which does not sponsor, authorize, or endorse this site. All other
trademarks and copyrights are the property of their respective owners. All rights reserved.
