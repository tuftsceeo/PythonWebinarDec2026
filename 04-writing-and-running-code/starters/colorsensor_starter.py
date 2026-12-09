# colorsensor_starter.py
# A starter program for the LEGO Education Color Sensor.
# Hold different colored bricks (or paper) in front of the sensor while it runs.
#
# Run it:   python colorsensor_starter.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4 starter files

import legoeducation as le
import time

# Connection Card (optional): set these to your card, or leave as None for "first found"
card_color = None      # e.g. le.LEGO_COLOR_AZURE
card_serial = None     # e.g. '3683'

colorsensor = le.ColorSensor()
colorsensor.connect(card_color=card_color, card_serial=card_serial)

if not colorsensor.connected:
    print('Error connecting to Color Sensor.')
    exit(1)

print('Show me some colors! (5 seconds)')
for i in range(50):                                       # 50 x 0.1 s = 5 seconds
    reading = colorsensor.sensor
    color_name = le.LEGO_COLOR_NAME_MAP[reading.color]    # number -> 'LEGO_COLOR_RED' etc.
    print(f'{color_name:20}  reflection: {reading.reflection:3}%   '
          f'RGB: ({reading.rawRed}, {reading.rawGreen}, {reading.rawBlue})   hue: {reading.hue}')
    time.sleep(0.1)

# Comparing to a color constant is how you make decisions:
if colorsensor.sensor.color == le.LEGO_COLOR_RED:
    print('The last thing I saw was red!')

# The sensor's own button light can show what it sees:
colorsensor.light_color(colorsensor.sensor.color)
colorsensor.beep()

# Try next: colorsensor.set_color_sensor_mode(le.COLOR_SENSOR_MODE_AMBIENT_LIGHT)
#           help(le.ColorSensor) lists everything.

colorsensor.disconnect()
exit(0)
