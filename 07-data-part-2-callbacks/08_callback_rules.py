# 08_callback_rules.py
# OPTIONAL DEMO: the two rules of callbacks, shown by breaking them on purpose.
#
#   Rule 1: NO hardware commands inside a callback (not even with blocking=False).
#           The package raises a RuntimeError. Update variables instead; act in the main loop.
#   Rule 2: Keep callbacks SHORT. All hardware shares one background helper; while your
#           callback runs, nothing else (including your main program's commands) can.
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python 08_callback_rules.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package (time for timing, warnings to tidy the output)
import legoeducation as le
import time
import warnings

# Breaking rule 1 also makes Python print a technical 'coroutine ... was never awaited'
# warning from inside the package. Hide it so the demo output stays readable.
warnings.filterwarnings('ignore', category=RuntimeWarning, message='.*never awaited')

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

# 5. Interact: break each rule on purpose

# ---- Rule 1 -------------------------------------------------------------------
error_message = None


def breaks_rule_1(data):
    global error_message
    if error_message is None:
        try:
            robot.motor_run(speed=30, motor=le.MOTOR_BOTH, blocking=False)   # NOT allowed in a callback
        except RuntimeError as error:
            error_message = str(error)


eye.set_notification_callback(breaks_rule_1)
time.sleep(0.5)
eye.set_notification_callback(None)
print('Rule 1 - a motor command inside a callback gives:')
print(f'   RuntimeError: {error_message}\n')

# ---- Rule 2 -------------------------------------------------------------------
started = time.time()
robot.motor_run_for_degrees(30, motor=le.MOTOR_BOTH)
quick = time.time() - started

eye.set_notification_callback(lambda data: time.sleep(0.5))   # a SLOW callback (bad!)
time.sleep(0.3)
started = time.time()
robot.motor_run_for_degrees(30, motor=le.MOTOR_BOTH)
slow = time.time() - started
eye.set_notification_callback(None)
time.sleep(0.6)

print('Rule 2 - the same small motor move took:')
print(f'   {quick:.2f} s with no callback')
print(f'   {slow:.2f} s while another device had a slow (0.5 s) callback')

# 6. Disconnect each device
robot.disconnect()
eye.disconnect()
exit(0)
