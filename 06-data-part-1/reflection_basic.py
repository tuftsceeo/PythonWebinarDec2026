# reflection_basic.py
# Read the Color Sensor's REFLECTION value for 5 seconds, then do some simple math
# with plain Python (no extra packages): count, total, average, lowest, highest.
#
# Move the sensor over light and dark surfaces while it runs!
# Run it:   python reflection_basic.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import time

DURATION = 5          # seconds

colorsensor = le.ColorSensor()
colorsensor.connect()
if not colorsensor.connected:
    print('Error connecting to Color Sensor.')
    exit(1)

count = 0
total = 0
lowest = None
highest = None

print(f'Reading reflection for {DURATION} seconds...')
start = time.time()
while time.time() - start < DURATION:
    value = colorsensor.sensor.reflection     # 0 (dark) ... 100 (bright)
    count = count + 1
    total = total + value
    if lowest is None or value < lowest:
        lowest = value
    if highest is None or value > highest:
        highest = value
    print(f'{time.time() - start:5.2f} s   reflection: {value:3}')
    time.sleep(0.1)   # the sensor sends a new value every 0.1 s by default

average = total / count
print(f'\n{count} readings   average: {average:.1f}   lowest: {lowest}   highest: {highest}')

colorsensor.disconnect()
exit(0)
