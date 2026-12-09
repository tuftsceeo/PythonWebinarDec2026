# live_plot.py
# A LIVE graph that updates while you play with the hardware.
# Pick what to watch with SOURCE below:
#   'controller'  - both Controller levers   (push them and watch the lines move)
#   'motor'       - Single Motor position    (turn the motor by hand!)
#   'color'       - Color Sensor reflection  (wave it over light and dark things)
#
# Needs:  pip install matplotlib
# Run it: python live_plot.py      (close the window to stop)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import time
from collections import deque
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

SOURCE = 'controller'      # 'controller', 'motor' or 'color'
WINDOW = 10                # seconds of history to show

# Set up the hardware and say how to read each value
if SOURCE == 'controller':
    hardware = le.Controller()
    readers = {'left lever': lambda: hardware.sensor.leftPercent,
               'right lever': lambda: hardware.sensor.rightPercent}
    y_limits = (-110, 110)
elif SOURCE == 'motor':
    hardware = le.SingleMotor()
    readers = {'absolute position': lambda: hardware.motor.absolutePosition}
    y_limits = (0, 360)
else:
    hardware = le.ColorSensor()
    readers = {'reflection': lambda: hardware.sensor.reflection}
    y_limits = (0, 100)

hardware.connect(device_notification_delay=20)
if not hardware.connected:
    print('Error connecting.')
    exit(1)

# A deque is a list that can throw away old items from the front quickly
times = deque()
history = {name: deque() for name in readers}

fig, ax = plt.subplots(figsize=(9, 4))
lines = {name: ax.plot([], [], label=name)[0] for name in readers}
ax.set_ylim(*y_limits)
ax.set_xlabel('time (seconds)')
ax.set_title(f'Live: {SOURCE}  (close this window to stop)')
ax.legend(loc='upper left')
ax.grid(alpha=0.3)
start = time.time()


def update(frame):
    """matplotlib calls this every 50 ms: read new values, drop old ones, redraw."""
    now = time.time() - start
    times.append(now)
    for name, read in readers.items():
        history[name].append(read())
    while times[0] < now - WINDOW:          # forget anything older than WINDOW seconds
        times.popleft()
        for values in history.values():
            values.popleft()
    for name, line in lines.items():
        line.set_data(times, history[name])
    ax.set_xlim(max(0, now - WINDOW), max(WINDOW, now))
    return list(lines.values())


animation = FuncAnimation(fig, update, interval=50, cache_frame_data=False)
plt.show()            # the program waits here until you close the window

hardware.disconnect()
exit(0)
