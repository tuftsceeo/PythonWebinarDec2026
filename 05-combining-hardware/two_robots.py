# two_robots.py
# Two of the SAME kind of device in one program: two Double Motors, told apart by Connection Cards.
# One Controller drives two robots:
#   left lever  -> left_robot  (both arms)
#   right lever -> right_robot (both arms)
#   push forward -> the arms turn forward, pull back -> backward, the further you push, the faster.
#   Lever in the middle -> that robot stops.
#
# Build: two robots from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
#        It's lever_throttle.py with a second robot: open the two files side by side to compare.
# Run it:   python two_robots.py       (runs for 30 seconds, or press Ctrl+C to stop)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 5

# 1. Import the LEGO Education package (math to spot "no reading yet", time for the timer)
import legoeducation as le
import math
import time

# Settings
# CHANGE THESE to your two robots' Connection Cards: (card color, card serial).
# Without cards, connect() takes the first Double Motor it finds, so you couldn't be sure which robot is which.
LEFT_CARD = (le.LEGO_COLOR_RED, '0303')
RIGHT_CARD = (le.LEGO_COLOR_ORANGE, '0606')
RUN_SECONDS = 30
DEAD_ZONE = 8          # lever readings between -8% and 8% count as "stopped"

# 2. Define one variable per device. Two of the same type, so the names say which robot is which.
controller = le.Controller()
left_robot = le.DoubleMotor()
right_robot = le.DoubleMotor()

# 3. Connect to each one, in turn. Only one Controller, so it needs no card; each robot is picked by its card.
controller.connect()
left_robot.connect(card_color=LEFT_CARD[0], card_serial=LEFT_CARD[1])
right_robot.connect(card_color=RIGHT_CARD[0], card_serial=RIGHT_CARD[1])

# 4. Check ALL three connections, and say which one failed
if not (controller.connected and left_robot.connected and right_robot.connected):
    print('Error connecting:')
    print(f'  controller (Controller):    {"OK" if controller.connected else "NOT CONNECTED"}')
    print(f'  left_robot (Double Motor):  {"OK" if left_robot.connected else "NOT CONNECTED: check its card"}')
    print(f'  right_robot (Double Motor): {"OK" if right_robot.connected else "NOT CONNECTED: check its card"}')
    exit(1)


# 5. Interact: each lever decides what one robot does
def throttle(percent):
    """Turn a lever reading (-100 to 100) into a speed. Near the middle counts as 0."""
    if math.isnan(percent) or abs(percent) < DEAD_ZONE:   # nan = no reading yet
        return 0
    return int(percent)


def drive(robot, speed):
    """Turn both arms of one robot at the same speed (negative = backward, 0 = stop)."""
    if speed == 0:
        robot.movement_stop()
    else:
        robot.movement_move_tank(speed, speed)


print(f'Left lever drives the left robot, right lever the right robot, for {RUN_SECONDS} seconds.')
last = None
start = time.time()

try:
    while time.time() - start < RUN_SECONDS:
        left = throttle(controller.sensor.leftPercent)
        right = throttle(controller.sensor.rightPercent)
        if last is None or abs(left - last[0]) >= 3 or abs(right - last[1]) >= 3:   # only when it changes
            drive(left_robot, left)
            drive(right_robot, right)
            print(f'left_robot: {left:4}%    right_robot: {right:4}%')
            last = (left, right)
        time.sleep(0.05)
except KeyboardInterrupt:
    print('Stopped with Ctrl+C')

# 6. Disconnect each device you connected
left_robot.movement_stop()
right_robot.movement_stop()
left_robot.disconnect()
right_robot.disconnect()
controller.disconnect()
exit(0)
