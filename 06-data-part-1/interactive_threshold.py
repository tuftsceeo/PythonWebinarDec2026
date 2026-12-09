# interactive_threshold.py
# Collect 10 seconds of reflection data, THEN explore it with sliders:
#   - "smoothing": average each point with its neighbours to remove jitter
#   - "threshold": the dividing line between "dark" and "light"
# The title counts how many times the data crossed from light to dark
# (for example: how many black lines did the sensor pass over?).
#
# Needs:  pip install numpy matplotlib
# Run it: python interactive_threshold.py      (close the window to finish)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import time
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

DURATION = 10

colorsensor = le.ColorSensor()
colorsensor.connect(device_notification_delay=20)
if not colorsensor.connected:
    print('Error connecting to Color Sensor.')
    exit(1)

print(f'Collecting {DURATION} s: slide the sensor across some dark lines on white paper!')
times, values = [], []
start = time.time()
while time.time() - start < DURATION:
    times.append(time.time() - start)
    values.append(colorsensor.sensor.reflection)
    time.sleep(0.02)
colorsensor.disconnect()
t = np.array(times)
raw = np.array(values, dtype=float)


def smooth(data, window):
    """Moving average: each point becomes the average of `window` neighbouring points."""
    if window <= 1:
        return data
    kernel = np.ones(window) / window
    return np.convolve(data, kernel, mode='same')


def count_dark_crossings(data, threshold):
    """How many times does the data go from above the threshold to below it?"""
    is_dark = data < threshold
    return int(np.sum(~is_dark[:-1] & is_dark[1:]))


fig, ax = plt.subplots(figsize=(9, 5))
fig.subplots_adjust(bottom=0.25)
ax.plot(t, raw, color='lightgray', label='raw data')
(smooth_line,) = ax.plot(t, raw, color='tab:blue', linewidth=2, label='smoothed')
threshold_line = ax.axhline(50, color='tab:red', linestyle='--', label='threshold')
ax.set_ylim(0, 100)
ax.set_xlabel('time (seconds)')
ax.set_ylabel('reflection (%)')
ax.legend(loc='upper right')
ax.grid(alpha=0.3)

smooth_slider = Slider(fig.add_axes([0.15, 0.10, 0.7, 0.03]), 'smoothing', 1, 25, valinit=1, valstep=1)
threshold_slider = Slider(fig.add_axes([0.15, 0.05, 0.7, 0.03]), 'threshold', 0, 100, valinit=50)


def redraw(_value=None):
    smoothed = smooth(raw, int(smooth_slider.val))
    threshold = threshold_slider.val
    smooth_line.set_ydata(smoothed)
    threshold_line.set_ydata([threshold, threshold])
    crossings = count_dark_crossings(smoothed, threshold)
    dark_share = 100 * np.mean(smoothed < threshold)
    ax.set_title(f'{crossings} light-to-dark crossings   |   {dark_share:.0f}% of the time below threshold')
    fig.canvas.draw_idle()


smooth_slider.on_changed(redraw)
threshold_slider.on_changed(redraw)
redraw()
plt.show()
exit(0)
