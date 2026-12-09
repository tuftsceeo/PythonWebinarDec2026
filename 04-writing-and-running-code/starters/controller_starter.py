# controller_starter.py
# A starter program for the LEGO Education Controller (two levers).
# Move the levers while it runs.
#
# Run it:   python controller_starter.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4 starter files

import legoeducation as le
import time

# Connection Card (optional): set these to your card, or leave as None for "first found"
card_color = None      # e.g. le.LEGO_COLOR_AZURE
card_serial = None     # e.g. '3683'

controller = le.Controller()
controller.connect(card_color=card_color, card_serial=card_serial)

if not controller.connected:
    print('Error connecting to Controller.')
    exit(1)

print('Move the levers! (5 seconds)')
for i in range(50):                                       # 50 x 0.1 s = 5 seconds
    left = controller.sensor.leftPercent                  # -100 ... 100
    right = controller.sensor.rightPercent
    bar_left = '#' * (abs(left) // 10)
    bar_right = '#' * (abs(right) // 10)
    print(f'left: {left:4}% {bar_left:10}   right: {right:4}% {bar_right:10}')

    # Use a lever to make a decision: light turns green when the left lever is pushed far
    if left > 80:
        controller.light_color(le.LEGO_COLOR_GREEN)
    time.sleep(0.1)

print(f'Lever angles right now: left {controller.sensor.leftAngle}, right {controller.sensor.rightAngle}')

# Try next: combine with a motor (see Section 5), or make a reaction-time game.
#           help(le.Controller) lists everything.

controller.disconnect()
exit(0)
