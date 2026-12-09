# save_to_csv.py
# Log Color Sensor readings to a CSV file you can open in Excel, Google Sheets, Numbers...
# Each row: time, color name, reflection, red, green, blue.
#
# Run it:   python save_to_csv.py
# (Uses only built-in Python modules: no extra packages needed.)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import csv
import time
from datetime import datetime

DURATION = 10        # seconds
SAMPLE_EVERY = 0.1   # seconds

colorsensor = le.ColorSensor()
colorsensor.connect()
if not colorsensor.connected:
    print('Error connecting to Color Sensor.')
    exit(1)

filename = datetime.now().strftime('colorsensor_%Y-%m-%d_%H-%M-%S.csv')
print(f'Logging for {DURATION} seconds to {filename} ...')

with open(filename, 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['time_s', 'color', 'reflection', 'red', 'green', 'blue'])   # header row
    start = time.time()
    rows = 0
    while time.time() - start < DURATION:
        s = colorsensor.sensor
        color_name = le.LEGO_COLOR_NAME_MAP[s.color].replace('LEGO_COLOR_', '').lower()
        writer.writerow([round(time.time() - start, 3), color_name, s.reflection, s.rawRed, s.rawGreen, s.rawBlue])
        rows += 1
        time.sleep(SAMPLE_EVERY)

colorsensor.disconnect()
print(f'Saved {rows} rows to {filename}')
exit(0)
