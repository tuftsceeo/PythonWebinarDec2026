# A two-sided remote control in a web page

`web_remote.py` turns your computer into a tiny web server. Open the page and tap **forward**, **stop** or **back** on
either side; each side of a Double Motor follows its own column, at its own speed. Built-in Python modules only, plus `legoeducation`.

```text
browser (buttons)  --HTTP-->  web_remote.py  --Bluetooth-->  Double Motor
```

**Build:** the robot from the LEGO Education lesson
[Strike a Pose](https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose) (3-5, lesson B128;
[building instructions, PDF](https://teach.legoeducation.com/assets/contentstack/B128_BI.pdf)): each side spins one arm.
Try one arm slowly forward and the other fast backward. On a Double Motor car, the same page is "tank steering".

## Run it
```bash
python web_remote.py          # opens http://127.0.0.1:8000 in your browser
python web_remote.py --lan    # also lets phones/tablets on the same Wi-Fi use it
```
Press **Ctrl+C** in the terminal to stop (the motors stop and disconnect). On the page, the space bar stops both sides.

**About `--lan`:** anyone on the same network who knows the address can control your robot. Use it only on networks you trust.
School networks often block device-to-device connections; if a phone can't reach it, that's probably why.

## How it works
- `GET /` sends the web page (HTML + a little JavaScript, all inside the Python file).
- Tapping a button sends `POST /set?side=left&dir=1&speed=50` (`dir` is 1 forward, 0 stop, -1 back).
- Python keeps each side's speed and calls `robot.movement_move_tank(left_speed, right_speed)`, or `robot.movement_stop()` when both are 0.

## Ideas
- Add buttons for the light color or a beep.
- Show live data on the page (battery level, each motor's position) with another URL that returns JSON.
- Swap the Double Motor for a Single Motor with one column of buttons.
