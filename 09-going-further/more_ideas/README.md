# More ideas

## Files
| File | What it does | Needs |
|---|---|---|
| `gui_dashboard.py` | A desktop control panel: a speed slider, Run/Stop buttons, and live motor position (tkinter, built into Python) | Single Motor (for example the toucan from [Twirling Toucan](https://teach.legoeducation.com/en-us/computer-science/lesson/twirling-toucan), K-2, lesson A128) |
| `keyboard_bridge.py` | Uses the Controller's levers to "press" W/A/S/D keys, so it can control games (the idea behind controlling Minecraft) | Controller, `pip install pynput`; on macOS allow VS Code under *Privacy & Security > Accessibility* |

`keyboard_bridge.py` is a sketch that hasn't been tested on hardware; read it before running it, because it sends real key presses to your computer.

## Using the Thonny editor instead of VS Code
Thonny (https://thonny.org) is a simple Python editor popular in schools. The steps are the same as in Section 2, just in different menus:
1. **Use Python 3.11 or newer.** Thonny comes with its own built-in Python, which may be *older* than 3.11. If so, `legoeducation` will not install.
   In **Tools > Options > Interpreter**, choose a Python 3.11+ that you installed from python.org, or create a **new virtual environment** from it there.
2. Install the package with **Tools > Manage packages...**: search for `legoeducation` and click **Install**. Check the publisher is LEGO Education (Section 2).
3. Open or paste any example from this repository and press the green **Run** button.
4. macOS: allow Thonny to use Bluetooth when asked.


## Other Python packages to explore with LEGO hardware
| Package | Idea |
|---|---|
| `opencv-python` | Webcam tracks a colored object; a Single Motor turns to follow it |
| `mediapipe` | Hand gestures (open hand, fist) start and stop motors |
| `pygame` | A real game controller drives a Double Motor car, or the LEGO Controller plays a pygame game |
| `tkinter` (built in) | Desktop control panels and dashboards (see `gui_dashboard.py`) |
| `pyttsx3` | The computer *speaks* the color the Color Sensor sees |
| `requests` | Fetch live data (weather, ISS position) and turn it into motion: a weather vane or dial |
| `pandas` | Analyze logged CSV data like a data scientist |
| `pynput` / `pyautogui` | Turn the hardware into a keyboard/mouse for any app or game |
