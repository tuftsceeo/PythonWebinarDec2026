# reflection_plot.py
# Collect 5 seconds of Color Sensor reflection data, then let numpy do the statistics
# and matplotlib draw the graph: data line, average line, +/- 1 standard deviation band,
# and markers for the lowest and highest readings.
#
# Needs:  pip install numpy matplotlib
# Run it: python reflection_plot.py      (close the graph window to finish)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import time
import numpy as np
import matplotlib.pyplot as plt

DURATION = 5            # seconds of data
SAMPLE_EVERY = 0.02     # seconds between readings (50 per second)

colorsensor = le.ColorSensor()
# device_notification_delay = how often (in ms) the sensor sends new data. Default is 100 ms.
# 20 ms = 50 new readings per second, so sampling every 0.02 s really gets new data.
colorsensor.connect(device_notification_delay=20)
if not colorsensor.connected:
    print('Error connecting to Color Sensor.')
    exit(1)

times = []
values = []
print(f'Collecting {DURATION} seconds of data... move the sensor over light and dark areas!')
start = time.time()
while time.time() - start < DURATION:
    times.append(time.time() - start)
    values.append(colorsensor.sensor.reflection)
    time.sleep(SAMPLE_EVERY)
colorsensor.disconnect()

# --- numpy: turn the lists into arrays and get the statistics in one line each ---
t = np.array(times)
v = np.array(values)
mean, std = v.mean(), v.std()
i_min, i_max = v.argmin(), v.argmax()
print(f'{len(v)} readings  mean={mean:.1f}  std={std:.1f}  min={v.min()}  max={v.max()}')

# --- matplotlib: draw it ---
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(t, v, color='tab:blue', linewidth=1.5, label='reflection')
ax.axhline(mean, color='black', linestyle='--', label=f'average = {mean:.1f}')
ax.axhspan(mean - std, mean + std, color='gray', alpha=0.15, label=f'+/- 1 std dev ({std:.1f})')
ax.plot(t[i_min], v[i_min], 'v', color='tab:red', markersize=10, label=f'lowest = {v[i_min]}')
ax.plot(t[i_max], v[i_max], '^', color='tab:green', markersize=10, label=f'highest = {v[i_max]}')
ax.set_xlabel('time (seconds)')
ax.set_ylabel('reflection (%)')
ax.set_ylim(0, 100)
ax.set_title(f'Color Sensor reflection: {len(v)} readings in {DURATION} s')
ax.legend(loc='upper right', fontsize='small')
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig('reflection_plot.png', dpi=150)   # also save a picture of the graph
print('Saved reflection_plot.png')
plt.show()
exit(0)
