# color_gate.py
# Color Sensor + Single Motor: a gate that reacts to colors.
#   - green brick in front of the sensor -> open the gate
#   - red brick                          -> close the gate
#   - and the motor's light always shows the color the sensor sees!
#     (A Python extra: the Coding Canvas can't change the light's color.)
# The same six steps as a one-device program (import, define, connect, check, interact, disconnect),
# done for each device.
#
# Build: the duck gate from the LEGO Education lesson "Quack the Code" (K-2, lesson A117)
#        https://teach.legoeducation.com/en-us/computer-science/lesson/quack-the-code
#        Any gate or flag on a Single Motor works too. Turn the motor's light toward you.
# Run it:   python color_gate.py        (runs for 20 seconds, or press Ctrl+C to stop)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 5

# 1. Import the LEGO Education package (and time, for the timer and short pauses)
import legoeducation as le
import time

# Settings: change these to match your build
RUN_SECONDS = 20
GATE_CLOSED = 0     # the motor's angle (0 to 359) when the gate is closed
GATE_OPEN = 90      # the motor's angle when the gate is open
# Does your gate rest at a different angle? Close it by hand, run this program, and look at the
# "closed gate is at" number it prints. Put that number in GATE_CLOSED (and change GATE_OPEN to match).

# 2. Define one variable per device, named for its JOB in this project
gate = le.SingleMotor()     # swings the gate
eye = le.ColorSensor()      # looks at the colors

# 3. Connect to each one, in turn
gate.connect()          # add card_color=..., card_serial=... to pick a specific one
eye.connect()

# 4. Check BOTH connections, and say which one failed.
#    Careful with the parentheses: "not" only applies to the thing right next to it.
#        if not gate.connected and eye.connected:      <- WRONG: means "(gate failed) AND (eye worked)"
#        if not (gate.connected and eye.connected):    <- right: "not (both connected)"
if not (gate.connected and eye.connected):
    print('Error connecting:')
    print(f'  gate (Single Motor): {"OK" if gate.connected else "NOT CONNECTED"}')
    print(f'  eye (Color Sensor):  {"OK" if eye.connected else "NOT CONNECTED"}')
    exit(1)

# 5. Interact: the eye senses, the program decides, the gate acts
time.sleep(0.2)                                           # give the first readings a moment to arrive
print(f'(closed gate is at {gate.motor.absolutePosition} degrees right now)')
print(f'Show colors to the sensor for {RUN_SECONDS} seconds. Green = open, red = close.')
gate.motor_run_to_absolute_position(GATE_CLOSED)          # start with the gate closed
last_color = None
start = time.time()

try:
    while time.time() - start < RUN_SECONDS:
        color = eye.sensor.color
        if color != last_color:                           # only react when the color CHANGES
            print('eye sees', le.LEGO_COLOR_NAME_MAP[color])
            gate.light_color(color)                       # same color constants work for lights!
            if color == le.LEGO_COLOR_GREEN:
                gate.motor_run_to_absolute_position(GATE_OPEN)     # open the gate
            elif color == le.LEGO_COLOR_RED:
                gate.motor_run_to_absolute_position(GATE_CLOSED)   # close the gate
            last_color = color
        time.sleep(0.05)
except KeyboardInterrupt:
    print('Stopped with Ctrl+C')

# 6. Disconnect each device you connected
gate.motor_stop()
gate.disconnect()
eye.disconnect()
exit(0)
