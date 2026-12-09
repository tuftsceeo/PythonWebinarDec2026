# 05_dance_queue.py
# CALLBACKS IN PRACTICE, way 2: EVERY EVENT, IN ORDER (a queue).
# Each colored card you show the Color Sensor is one dance move. A move takes about 2 seconds,
# so you can show cards faster than the robot can dance them. Show several, quickly!
#   - OBSERVE: the callback sees every new card...
#   - STORE:   ...and adds it to the END of a queue: a waiting line that remembers every card, in order
#   - ACT:     the main loop takes the FIRST card in line whenever the arms are free, and dances it
# No card gets lost, and the moves happen in the order you showed them ("what should the robot do NEXT?").
# Compare 04_green_go_red_stop.py, where only the latest color matters. If this program kept just the
# latest card, the cards you showed during a move would be lost: only the last one would get danced.
#
# Needs: one Double Motor + one Color Sensor
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): its two arms spin on
#        the Double Motor's two motors. Put a Color Sensor next to it. (Any Double Motor build works.)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
# Run it:   python 05_dance_queue.py        (show the red card to finish)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package (queue for the waiting line, time for the timer)
import legoeducation as le
import queue
import time

# Settings: what each card means, and how far each move turns
CARD_MOVES = {                                   # card color: (name, which arm or arms turn)
    le.LEGO_COLOR_BLUE: ('left arm', le.MOTOR_LEFT),
    le.LEGO_COLOR_YELLOW: ('right arm', le.MOTOR_RIGHT),
    le.LEGO_COLOR_GREEN: ('both arms', le.MOTOR_BOTH),
    le.LEGO_COLOR_RED: ('finish', None),         # waits its turn too: after the moves already in line
}
DEGREES_PER_MOVE = 720      # two full turns per move, about 2 seconds
SPEED = 50
MAX_SECONDS = 60            # safety: stop after a minute no matter what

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

# 5. Interact: the callback OBSERVES and STORES; the main loop ACTS

# STORE: a queue, the waiting line. The callback adds cards at the end; the main loop takes them from the front.
cards_in_line = queue.Queue()
last_color = None


# OBSERVE: the callback. It never moves the robot; it only puts each NEW card in line.
def on_color_data(data):
    global last_color          # (cards_in_line needs no "global": we add to it, we don't replace it)
    for item in le.device_notification_parser(data):
        if isinstance(item, le.ColorSensorNotification) and item.color != last_color:
            last_color = item.color                    # the sensor sees something new
            if item.color in CARD_MOVES:               # one of our cards (not the empty table)
                cards_in_line.put(item.color)          # add it to the END of the line
                name = CARD_MOVES[item.color][0]
                print(f'          card in line: {name:<9} ({cards_in_line.qsize()} waiting)')


eye.set_notification_callback(on_color_data)

# ACT: the main loop takes the first card in line whenever the arms are free
print('Cards: BLUE = left arm, YELLOW = right arm, GREEN = both arms, RED = finish.')
print('Show several, quickly: the robot dances them one at a time, in order.')
start = time.time()
finished = False
while not finished and time.time() - start < MAX_SECONDS:
    if not cards_in_line.empty():                      # is a card waiting?
        card = cards_in_line.get()                     # take the FIRST card in line
        name, arms = CARD_MOVES[card]
        if name == 'finish':
            print(f'{time.time() - start:5.1f} s  finish card: done!')
            robot.beep(pattern=le.SOUND_PATTERN_BEEP_UP_MIDDLE_DOWN)
            finished = True
        else:
            print(f'{time.time() - start:5.1f} s  dancing: {name:<9}   ({cards_in_line.qsize()} more in line)')
            robot.motor_run_for_degrees(DEGREES_PER_MOVE, speed=SPEED, motor=arms)  # the program WAITS here,
                                                                                     # while the callback keeps lining up cards
    time.sleep(0.05)

if not finished:
    print(f"Time's up: {cards_in_line.qsize()} card(s) still in line.")

# 6. Disconnect (switch the callback off first)
eye.set_notification_callback(None)
robot.motor_stop(motor=le.MOTOR_BOTH)
robot.disconnect()
eye.disconnect()
exit(0)
