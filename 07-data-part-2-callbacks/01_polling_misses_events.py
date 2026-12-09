# 01_polling_misses_events.py
# THE PROBLEM. The robot's arms do four long moves (4 full turns each). While a move is running, the program is
# stuck waiting on that line, so it can only check the Color Sensor BETWEEN moves.
# Flash a RED brick in front of the sensor a few times during the moves...
# ...and see how many the program actually noticed.
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python 01_polling_misses_events.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package
import legoeducation as le

# 2. Define one variable per device
robot = le.DoubleMotor()    # the spinning arms
eye = le.ColorSensor()      # watches for colors

# 3. Connect to each one
robot.connect()
eye.connect()

# 4. Check both connections
if not (robot.connected and eye.connected):
    print('Error connecting: need one Double Motor and one Color Sensor.')
    exit(1)

# 5. Interact: four long moves, checking the sensor only between them
red_count = 0
was_red = False

print('The arms will do 4 long moves. Flash a RED brick at the sensor a few times!')
for move in range(4):
    robot.motor_run_for_degrees(1440, speed=50, motor=le.MOTOR_BOTH)    # takes a few seconds: the program WAITS here
    # We only get to look at the sensor here, between moves:
    is_red = (eye.sensor.color == le.LEGO_COLOR_RED)
    if is_red and not was_red:                      # count each NEW red (not the same one twice)
        red_count += 1
    was_red = is_red
    print(f'after move {move + 1}: red flashes counted so far = {red_count}')

print(f'\nPolling counted {red_count} red flashes. How many did you really show?')

# 6. Disconnect each device
robot.disconnect()
eye.disconnect()
exit(0)
