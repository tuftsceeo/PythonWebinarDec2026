# keyboard_bridge.py
# SKETCH (not tested on hardware): use the LEGO Education Controller as a game controller
# for ANY game by pretending to press keyboard keys. This is the idea behind using the
# Controller to play Minecraft: the game needs no changes, Python "types" for you.
#
#   left lever forward  -> hold W   (walk forward)     left lever back  -> hold S
#   right lever forward -> hold D   (strafe right)     right lever back -> hold A
#
# Needs:  pip install pynput
# macOS:  System Settings > Privacy & Security > Accessibility (and Input Monitoring):
#         allow VS Code / your terminal, or the key presses will be ignored.
# Run it, then click into your game window. Press Ctrl+C in the terminal to stop.
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 9 (going further)

import time

import legoeducation as le
from pynput.keyboard import Controller as Keyboard

THRESHOLD = 40          # how far (in %) a lever must move before a key is held down
keyboard = Keyboard()
held = set()            # keys we are currently holding down


def hold(key, should_hold):
    if should_hold and key not in held:
        keyboard.press(key)
        held.add(key)
    elif not should_hold and key in held:
        keyboard.release(key)
        held.discard(key)


controller = le.Controller()
controller.connect()
if not controller.connected:
    print('Error connecting to Controller.')
    exit(1)

print('Bridge running: click into your game window. Ctrl+C here to stop.')
try:
    while True:
        left = controller.sensor.leftPercent
        right = controller.sensor.rightPercent
        hold('w', left > THRESHOLD)
        hold('s', left < -THRESHOLD)
        hold('d', right > THRESHOLD)
        hold('a', right < -THRESHOLD)
        time.sleep(0.02)
except KeyboardInterrupt:
    pass
finally:
    for key in list(held):
        hold(key, False)       # never leave a key stuck "down"
    controller.disconnect()
