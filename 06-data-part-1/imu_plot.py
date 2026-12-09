# imu_plot.py
# The Double Motor has a motion sensor (IMU) inside. Record 6 seconds of it while you
# pick up, tilt, and shake the Double Motor, then plot:
#   Figure 1: accelerometer X, Y, Z as three graphs stacked on top of each other
#   Figure 2: tilt angles (yaw, pitch, roll) together on one graph
#
# Needs:  pip install numpy matplotlib
# Run it: python imu_plot.py      (close the graph windows to finish)
#
# NOTE: the values are shown in the units the hardware reports (not converted).
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 6

import legoeducation as le
import time
import numpy as np
import matplotlib.pyplot as plt

DURATION = 6
SAMPLE_EVERY = 0.02

doublemotor = le.DoubleMotor()
doublemotor.connect(device_notification_delay=20)   # 50 readings per second
if not doublemotor.connected:
    print('Error connecting to Double Motor.')
    exit(1)

rows = []   # each row: time, accX, accY, accZ, yaw, pitch, roll
print(f'Recording for {DURATION} seconds: pick up, tilt and shake the Double Motor!')
start = time.time()
while time.time() - start < DURATION:
    imu = doublemotor.imu_device
    rows.append([time.time() - start, imu.accelerometerX, imu.accelerometerY, imu.accelerometerZ,
                 imu.yaw, imu.pitch, imu.roll])
    time.sleep(SAMPLE_EVERY)
doublemotor.disconnect()

data = np.array(rows)          # a 2-D array: one row per reading, one column per value
t = data[:, 0]                 # column 0 = time, column 1 = accX, ...

# Figure 1: three stacked graphs sharing one time axis
fig1, axes = plt.subplots(3, 1, sharex=True, figsize=(9, 6))
for ax, column, name, color in zip(axes, [1, 2, 3], ['X', 'Y', 'Z'], ['tab:red', 'tab:green', 'tab:blue']):
    ax.plot(t, data[:, column], color=color)
    ax.set_ylabel(f'accel {name}')
    ax.grid(alpha=0.3)
axes[0].set_title('Double Motor accelerometer')
axes[-1].set_xlabel('time (seconds)')
fig1.tight_layout()

# Figure 2: three lines on one graph
fig2, ax = plt.subplots(figsize=(9, 4))
for column, name in zip([4, 5, 6], ['yaw', 'pitch', 'roll']):
    ax.plot(t, data[:, column], label=name)
ax.set_title('Double Motor orientation')
ax.set_xlabel('time (seconds)')
ax.set_ylabel('angle')
ax.legend()
ax.grid(alpha=0.3)
fig2.tight_layout()

plt.show()
exit(0)
