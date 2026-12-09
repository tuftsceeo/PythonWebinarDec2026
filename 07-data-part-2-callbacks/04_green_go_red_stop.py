# 04_green_go_red_stop.py
# CALLBACKS IN PRACTICE, way 1: JUST THE LATEST (one variable).
# Green brick: the robot's arms spin. Red brick: they stop.
#   - OBSERVE: the callback watches the Color Sensor...
#   - STORE:   ...and rewrites ONE variable, `wanted`: what the colors are asking for right now
#   - ACT:     the main loop keeps the robot's `state` (STOP or GO) and sends motor commands only
#              when `wanted` and `state` differ
# The callback may rewrite `wanted` many times between two looks, and that's fine: only the newest
# value matters ("what should the robot be doing NOW?"). A list of every green and red would just be
# old news. For "every event, in order", see 05_dance_queue.py.
#
# Why not start/stop the motor inside the callback? Because the package does not allow
# hardware commands inside a callback (you get a RuntimeError). Callbacks OBSERVE;
# the main loop ACTS.
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python 04_green_go_red_stop.py       (20 seconds, or Ctrl+C to stop)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package (and time, for the timer)
import legoeducation as le
import time

RUN_SECONDS = 20

# 2. Define one variable per device
robot = le.DoubleMotor()    # the spinning arms
eye = le.ColorSensor()      # watches for green and red

# 3. Connect to each one
robot.connect()
eye.connect()

# 4. Check both connections
if not (robot.connected and eye.connected):
    print('Error connecting: need one Double Motor and one Color Sensor.')
    exit(1)

# 5. Interact: the callback OBSERVES and STORES; the main loop ACTS

# STORE: one variable, rewritten every time (just the latest)
wanted = 'STOP'      # what the colors are asking for right now


# OBSERVE: the callback. It never moves the robot; it only rewrites `wanted`.
def on_color_data(data):
    global wanted
    for item in le.device_notification_parser(data):
        if isinstance(item, le.ColorSensorNotification):
            if item.color == le.LEGO_COLOR_GREEN:
                wanted = 'GO'
            elif item.color == le.LEGO_COLOR_RED:
                wanted = 'STOP'
            # any other color: keep doing whatever we were doing


eye.set_notification_callback(on_color_data)

# ACT: the main loop keeps the robot's state, and changes it when the latest `wanted` is different
print(f'Green brick = GO, red brick = STOP. Running for {RUN_SECONDS} seconds.')
state = 'STOP'
robot.light_color(le.LEGO_COLOR_RED)
start = time.time()
try:
    while time.time() - start < RUN_SECONDS:
        if wanted != state:                    # the colors want something new: act on it here
            if wanted == 'GO':
                robot.motor_run(speed=50, motor=le.MOTOR_BOTH)
                robot.light_color(le.LEGO_COLOR_GREEN)
            else:
                robot.motor_stop(motor=le.MOTOR_BOTH)
                robot.light_color(le.LEGO_COLOR_RED)
            state = wanted
            print(f'{time.time() - start:5.1f} s  ->  {state}')
        time.sleep(0.05)
except KeyboardInterrupt:
    print('Stopped with Ctrl+C')

# 6. Disconnect (switch the callback off and stop the arms first)
eye.set_notification_callback(None)
robot.motor_stop(motor=le.MOTOR_BOTH)
robot.disconnect()
eye.disconnect()
exit(0)
