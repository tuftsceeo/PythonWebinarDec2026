# lever_throttle.py
# Controller + Double Motor: each lever is a "throttle" for one of the Double Motor's two motors.
#   left lever -> left motor, right lever -> right motor
#   push forward -> that side turns forward, pull back -> backward,
#   the further you push, the faster it goes. Lever in the middle -> that side stops.
#
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): each lever
#        spins one arm. https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
#        (On a Double Motor car, the same program is "tank steering".)
#        Got two of these robots? two_robots.py drives one with each lever.
# Run it:   python lever_throttle.py       (runs for 30 seconds, or press Ctrl+C to stop)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 5

# 1. Import the LEGO Education package (math to spot "no reading yet", time for the timer)
import legoeducation as le
import math
import time

# Settings
RUN_SECONDS = 30
DEAD_ZONE = 8          # lever readings between -8% and 8% count as "stopped"

# 2. Define one variable per device, named for its job
controller = le.Controller()
robot = le.DoubleMotor()

# 3. Connect to each one, in turn
controller.connect()
robot.connect()

# 4. Check both connections, and say which one failed
if not (controller.connected and robot.connected):
    print('Error connecting:')
    print(f'  controller (Controller): {"OK" if controller.connected else "NOT CONNECTED"}')
    print(f'  robot (Double Motor):    {"OK" if robot.connected else "NOT CONNECTED"}')
    exit(1)


# 5. Interact: the levers decide, the robot's arms act
def throttle(percent):
    """Turn a lever reading (-100 to 100) into a speed. Near the middle counts as 0."""
    if math.isnan(percent) or abs(percent) < DEAD_ZONE:   # nan = no reading yet
        return 0
    return int(percent)


print(f'Use the two levers as throttles for {RUN_SECONDS} seconds.')
last = None
start = time.time()

try:
    while time.time() - start < RUN_SECONDS:
        left = throttle(controller.sensor.leftPercent)
        right = throttle(controller.sensor.rightPercent)
        if last is None or abs(left - last[0]) >= 3 or abs(right - last[1]) >= 3:   # only when it changes
            if left == 0 and right == 0:
                robot.movement_stop()
            else:
                robot.movement_move_tank(left, right)     # each side its own speed (negative = backward)
            print(f'left: {left:4}%    right: {right:4}%')
            last = (left, right)
        time.sleep(0.05)
except KeyboardInterrupt:
    print('Stopped with Ctrl+C')

# 6. Disconnect each device you connected
robot.movement_stop()
robot.disconnect()
controller.disconnect()
exit(0)
