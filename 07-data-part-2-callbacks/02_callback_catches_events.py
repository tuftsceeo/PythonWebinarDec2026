# 02_callback_catches_events.py
# THE FIX. Same four long moves, but now a CALLBACK function watches the Color Sensor.
# The hardware sends new data about 10 times per second, and the package calls our
# function EVERY time - even while the main program is stuck waiting for a move.
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python 02_callback_catches_events.py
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

# 5. Interact: the same four long moves, with a callback watching the sensor the whole time
red_count = 0
was_red = False


# The callback: the package calls this function for EVERY new batch of sensor data.
# Keep it short and quick: look at the data, update some variables, done.
def on_color_data(data):
    global red_count, was_red          # we want to change the variables defined outside
    for item in le.device_notification_parser(data):        # unpack the raw data...
        if isinstance(item, le.ColorSensorNotification):     # ...and keep the color part
            is_red = (item.color == le.LEGO_COLOR_RED)
            if is_red and not was_red:
                red_count += 1
            was_red = is_red


eye.set_notification_callback(on_color_data)        # "call on_color_data whenever data arrives"

print('The arms will do 4 long moves. Flash a RED brick at the sensor a few times!')
for move in range(4):
    robot.motor_run_for_degrees(1440, speed=50, motor=le.MOTOR_BOTH)    # still waits here... but the callback keeps watching
    print(f'after move {move + 1}: red flashes counted so far = {red_count}')

eye.set_notification_callback(None)                 # stop calling our function
print(f'\nThe callback counted {red_count} red flashes.')

# 6. Disconnect each device
robot.disconnect()
eye.disconnect()
exit(0)
