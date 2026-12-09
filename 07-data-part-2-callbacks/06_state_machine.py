# 06_state_machine.py
# PUTTING IT TOGETHER: a queue of events feeding a STATE MACHINE with a table of rules.
# Story: a dancing robot (its arms spin on a Double Motor) controlled by colored cards shown to a Color Sensor.
#
#            green             yellow
#   WAITING -------> RUNNING ---------> PAUSED
#      |              ^   |               |
#      |              |   +-- green ------+   (green again: back to RUNNING)
#      |   red        |       red             red
#      +--------------+-----------> DONE <----+
#
# The robot is always in exactly one named STATE, and what a card means depends on that state:
# yellow pauses a RUNNING robot but does nothing to a WAITING one. So every event matters, in order,
# which is why the callback uses a queue, as in 05_dance_queue.py.
#   - OBSERVE + STORE: the callback turns raw sensor data into EVENTS ("the color just changed to GREEN")
#     and adds them to a queue. It never misses a change.
#   - ACT: the main loop takes events out of the queue, looks up the next state in a table,
#     and runs that state's action (arms + light + a different sound for each state, so you can
#     hear the state even when the light is hidden inside the model).
# A new behavior is a new row in the table, not another tangle of ifs.
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python 06_state_machine.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package (queue for the events, time for the timer)
import legoeducation as le
import queue
import time

MAX_SECONDS = 60       # safety: stop after a minute no matter what

# 2. Define one variable per device
robot = le.DoubleMotor()    # the dancing arms
eye = le.ColorSensor()      # reads the cards

# 3. Connect to each one
robot.connect()
eye.connect()

# 4. Check both connections
if not (robot.connected and eye.connected):
    print('Error connecting: need one Double Motor and one Color Sensor.')
    exit(1)

# 5. Interact: the callback OBSERVES and STORES events; the main loop (the state machine) ACTS

# ---- Observe + store: the callback turns colors into events, in a queue ----------
events = queue.Queue()
last_color = None


def on_color_data(data):
    global last_color
    for item in le.device_notification_parser(data):
        if isinstance(item, le.ColorSensorNotification) and item.color != last_color:
            last_color = item.color
            events.put(item.color)          # e.g. le.LEGO_COLOR_GREEN


eye.set_notification_callback(on_color_data)

# ---- The rules: (current state, event) -> next state -------------------------------
TRANSITIONS = {
    ('WAITING', le.LEGO_COLOR_GREEN): 'RUNNING',
    ('WAITING', le.LEGO_COLOR_RED): 'DONE',
    ('RUNNING', le.LEGO_COLOR_YELLOW): 'PAUSED',
    ('RUNNING', le.LEGO_COLOR_RED): 'DONE',
    ('PAUSED', le.LEGO_COLOR_GREEN): 'RUNNING',
    ('PAUSED', le.LEGO_COLOR_RED): 'DONE',
}


# ---- What to do when we ENTER each state -------------------------------------------
def enter_state(state):
    print(f'-> {state}')
    if state == 'WAITING':
        robot.motor_stop(motor=le.MOTOR_BOTH)
        robot.light_color(le.LEGO_COLOR_WHITE, pattern=le.LIGHT_PATTERN_BREATHE)
    elif state == 'RUNNING':
        robot.motor_run(speed=40, motor=le.MOTOR_BOTH)     # both arms spin
        robot.light_color(le.LEGO_COLOR_GREEN)
        robot.beep(frequency=880)                          # high beep: running
    elif state == 'PAUSED':
        robot.motor_stop(motor=le.MOTOR_BOTH)
        robot.light_color(le.LEGO_COLOR_YELLOW, pattern=le.LIGHT_PATTERN_LONG_BLINK)
        robot.beep(frequency=440)                          # low beep: paused
    elif state == 'DONE':
        robot.motor_stop(motor=le.MOTOR_BOTH)
        robot.light_color(le.LEGO_COLOR_RED)
        robot.beep(pattern=le.SOUND_PATTERN_BEEP_UP_MIDDLE_DOWN)


# ---- Act: the main loop takes the next event and changes state --------------------
state = 'WAITING'
enter_state(state)
print('Show cards: GREEN = run, YELLOW = pause, RED = finish.')
start = time.time()
while state != 'DONE' and time.time() - start < MAX_SECONDS:
    try:
        color = events.get(timeout=0.1)     # wait up to 0.1 s for the next event
    except queue.Empty:
        continue                            # no event: a good place for "while running" jobs
    next_state = TRANSITIONS.get((state, color))
    if next_state:                          # ignore events that don't matter in this state
        state = next_state
        enter_state(state)

# 6. Disconnect (switch the callback off and stop the arms first)
eye.set_notification_callback(None)
robot.motor_stop(motor=le.MOTOR_BOTH)
robot.disconnect()
eye.disconnect()
exit(0)
