# advanced_command_worker.py
# FOR EXPERIENCED PROGRAMMERS: react to sensor events with hardware commands WITHOUT a
# polling main loop, by handing commands to a separate worker thread.
#
# Callbacks run on the package's background event-loop thread, where hardware commands
# are not allowed. A normal thread *is* allowed to send commands, so:
#     callback  --(queue)-->  worker thread  --> motor commands
# The main thread is then free to do anything else (here it just sleeps).
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python advanced_command_worker.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7 (presenter extra)

# 1. Import the LEGO Education package (plus queue and threading for the worker, time for the timer)
import legoeducation as le
import queue
import threading
import time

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

# 5. Interact: the callback queues command jobs; a worker thread performs them
commands = queue.Queue()
STOP_WORKER = object()


def worker():
    """Runs in its own thread: takes jobs off the queue and performs them in order."""
    while True:
        job = commands.get()
        if job is STOP_WORKER:
            break
        job()


worker_thread = threading.Thread(target=worker, daemon=True)
worker_thread.start()

last_color = None


def on_color_data(data):
    global last_color
    for item in le.device_notification_parser(data):
        if isinstance(item, le.ColorSensorNotification) and item.color != last_color:
            last_color = item.color
            if item.color == le.LEGO_COLOR_GREEN:
                commands.put(lambda: robot.motor_run(speed=50, motor=le.MOTOR_BOTH))
            elif item.color == le.LEGO_COLOR_RED:
                commands.put(lambda: robot.motor_stop(motor=le.MOTOR_BOTH))
            commands.put(lambda c=item.color: robot.light_color(c))


eye.set_notification_callback(on_color_data)
print('Green = run, red = stop, for 15 seconds. The main thread is just sleeping!')
time.sleep(15)

eye.set_notification_callback(None)
commands.put(STOP_WORKER)
worker_thread.join(timeout=5)
robot.motor_stop(motor=le.MOTOR_BOTH)

# 6. Disconnect each device
robot.disconnect()
eye.disconnect()
exit(0)
