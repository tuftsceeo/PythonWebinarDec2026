# 07_record_blocking_move.py
# A callback is also a great DATA LOGGER: it can record the motor WHILE the main program
# is stuck inside a blocking command. Here we record two moves with different
# acceleration settings, then plot position and speed against time.
# A third way for a callback to store what it sees: not just the latest (04), not a waiting line
# that gets used up (05), but a list that KEEPS every reading, to analyze and graph afterwards.
#
# Needs:  one Single Motor;  pip install matplotlib
# Build:  the toucan from the LEGO Education lesson "Twirling Toucan" (K-2, lesson A128), or any Single Motor
#         https://teach.legoeducation.com/en-us/computer-science/lesson/twirling-toucan
# Run it: python 07_record_blocking_move.py      (close the graph window to finish)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package (time for the clock, matplotlib for the graph)
import legoeducation as le
import time
import matplotlib.pyplot as plt

# 2. Define a variable for the device
motor = le.SingleMotor()

# 3. Connect, asking for 50 updates per second instead of the usual 10
motor.connect(device_notification_delay=20)

# 4. Check the connection
if not motor.connected:
    print('Error connecting to Single Motor.')
    exit(1)

# 5. Interact: the callback records every reading while the main program makes two blocking moves
samples = []          # (time, position, speed) - filled in by the callback
start = time.time()


def record(data):
    for item in le.device_notification_parser(data):
        if isinstance(item, le.MotorNotification):
            samples.append((time.time() - start, item.position, item.speed))


motor.motor_reset_relative_position()
motor.set_notification_callback(record)

marks = []            # when each move started, for labels on the graph
motor.motor_set_acceleration(10, 10)               # gentle start and stop
marks.append((time.time() - start, 'gentle (10, 10)'))
motor.motor_run_for_degrees(720, speed=80)         # blocking: but the callback keeps recording
time.sleep(0.5)
motor.motor_set_acceleration(100, 100)             # snappy start and stop
marks.append((time.time() - start, 'snappy (100, 100)'))
motor.motor_run_for_degrees(720, speed=80, direction=le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE)
time.sleep(0.5)

motor.set_notification_callback(None)

# 6. Disconnect
motor.disconnect()
print(f'Recorded {len(samples)} samples.')

# Then: graph what the callback recorded

t = [s[0] for s in samples]
fig, (ax_pos, ax_speed) = plt.subplots(2, 1, sharex=True, figsize=(9, 6))
ax_pos.plot(t, [s[1] for s in samples], color='tab:blue')
ax_pos.set_ylabel('position (degrees)')
ax_speed.plot(t, [s[2] for s in samples], color='tab:orange')
ax_speed.set_ylabel('speed (%)')
ax_speed.set_xlabel('time (seconds)')
for when, label in marks:
    for ax in (ax_pos, ax_speed):
        ax.axvline(when, color='gray', linestyle=':')
    ax_pos.annotate(label, (when, 0), xytext=(4, 4), textcoords='offset points', fontsize='small')
for ax in (ax_pos, ax_speed):
    ax.grid(alpha=0.3)
ax_pos.set_title('What the motor did during two blocking moves')
fig.tight_layout()
plt.show()
exit(0)
