# spin_scan.py
# A "radar" scan with the Color Sensor. The Double Motor slowly spins the Color Sensor around in a
# circle, looking down at a white table with a few dark LEGO bricks around it. Python records the
# reflection and the motor's angle for a few full turns, then draws:
#   1. reflection over time: the same dips come back every turn, one for each brick
#   2. a "radar" map: reflection at each angle, so you can see WHERE the bricks are
#
# Build: the music machine from the LEGO Education lesson "Spin a Song" (3-5, lesson B108). Put it on
#        white paper, and put dark bricks under the sensor's path instead of colored ones.
#        https://teach.legoeducation.com/en-us/computer-science/lesson/spin-a-song
# Needs:  pip install numpy matplotlib
# Run it: python spin_scan.py      (spins for 20 seconds, then shows the graphs; close the window to finish)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import time
import numpy as np
import matplotlib.pyplot as plt

SCAN_SECONDS = 20          # how long to spin and record
SAMPLE_EVERY = 0.02        # seconds between readings (50 per second)
BASE_MOTOR = le.MOTOR_LEFT # the Double Motor side that turns the sensor (try le.MOTOR_RIGHT if the other one spins)
BASE_SPEED = 15            # slow and steady
DEGREES_PER_TURN = 360     # motor degrees for one full circle of the sensor (more if gears slow it down)

machine = le.DoubleMotor()
colorsensor = le.ColorSensor()
machine.connect(device_notification_delay=20)        # 50 new readings per second from both
colorsensor.connect(device_notification_delay=20)
if not (machine.connected and colorsensor.connected):
    print('Error connecting: need one Double Motor and one Color Sensor.')
    exit(1)

times, angles, values = [], [], []
print(f'Spinning and recording for {SCAN_SECONDS} seconds...')
machine.motor_reset_relative_position(motor=BASE_MOTOR)   # start counting degrees from 0
machine.motor_run(speed=BASE_SPEED, motor=BASE_MOTOR)
start = time.time()
try:
    while time.time() - start < SCAN_SECONDS:
        times.append(time.time() - start)
        angles.append(machine.motor[BASE_MOTOR].position)   # keeps counting past 360
        values.append(colorsensor.sensor.reflection)
        time.sleep(SAMPLE_EVERY)
finally:
    machine.motor_stop(motor=BASE_MOTOR)
    machine.disconnect()
    colorsensor.disconnect()

# --- numpy: clean up, then work out where on the circle each reading was taken ---
t = np.array(times)
degrees = np.array(angles, dtype=float)
v = np.array(values, dtype=float)
ok = ~np.isnan(degrees) & ~np.isnan(v)          # skip anything read before the first data arrived
t, degrees, v = t[ok], degrees[ok], v[ok]
if len(v) < 2:
    print('No data recorded. Is the sensor connected?')
    exit(1)
turns = np.abs(degrees) / DEGREES_PER_TURN                          # 0, 0.5, 1.0, 1.5, ...
angle = np.radians((np.abs(degrees) % DEGREES_PER_TURN) * 360 / DEGREES_PER_TURN)   # 0 to 2*pi
threshold = (v.min() + v.max()) / 2                                 # halfway between dark and light
dark = v < threshold
patches = int(np.sum(dark[1:] & ~dark[:-1]))                        # light-to-dark changes
print(f'{len(v)} readings over {turns[-1]:.1f} turns; reflection {v.min():.0f} to {v.max():.0f}')
if turns[-1] >= 1:
    print(f'{patches} dark patches, so about {patches / turns[-1]:.1f} bricks around the circle')

# --- matplotlib: the pattern over time, and the "radar" map ---
fig = plt.figure(figsize=(11, 4.8))
ax_time = fig.add_subplot(1, 2, 1)
ax_time.plot(t, v, color='tab:blue', linewidth=1)
ax_time.axhline(threshold, color='black', linestyle='--', label=f'dark below {threshold:.0f}')
ax_time.set(title='Reflection over time: the pattern repeats every turn', xlabel='time (seconds)',
            ylabel='reflection (%)', ylim=(0, 100))
ax_time.legend(loc='lower right', fontsize='small')
ax_time.grid(alpha=0.3)

ax_radar = fig.add_subplot(1, 2, 2, projection='polar')
dots = ax_radar.scatter(angle, v, c=turns, cmap='viridis', s=6)
ax_radar.set_ylim(0, 100)
ax_radar.set_title('Where are the bricks?\n(dark bricks pull the ring inward)')
fig.colorbar(dots, ax=ax_radar, pad=0.1, label='turn number')
fig.tight_layout()
fig.savefig('spin_scan.png', dpi=150)   # also save a picture of the graphs
print('Saved spin_scan.png')
plt.show()
exit(0)
