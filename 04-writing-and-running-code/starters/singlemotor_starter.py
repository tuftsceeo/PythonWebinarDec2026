# singlemotor_starter.py
# A starter program for the LEGO Education Single Motor: run it, read it, change it!
#
# Run it:   python singlemotor_starter.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4 starter files

import legoeducation as le
import time

# Connection Card (optional): set these to your card, or leave as None for "first found"
card_color = None      # e.g. le.LEGO_COLOR_AZURE
card_serial = None     # e.g. '3683'

singlemotor = le.SingleMotor()
singlemotor.connect(card_color=card_color, card_serial=card_serial)

if not singlemotor.connected:
    print('Error connecting to Single Motor.')
    exit(1)

# --- Moving the motor -------------------------------------------------------
singlemotor.motor_run_for_degrees(90)                     # quarter turn clockwise
singlemotor.motor_run_for_degrees(90, direction=le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE)
singlemotor.motor_run_for_time(1500, speed=25)            # 1.5 seconds at 25% speed
singlemotor.motor_run_to_absolute_position(180)           # point to the 180-degree mark

# --- Reading the motor while it runs ---------------------------------------
singlemotor.motor_reset_relative_position()               # call the current position "0"
singlemotor.motor_run(speed=40)                           # start running (keeps going!)
for i in range(20):                                       # 20 x 0.1 s = 2 seconds
    print(f'position: {singlemotor.motor.position:5}   speed: {singlemotor.motor.speed:4}')
    time.sleep(0.1)
singlemotor.motor_stop()

# --- Light and sound --------------------------------------------------------
singlemotor.light_color(le.LEGO_COLOR_GREEN, pattern=le.LIGHT_PATTERN_BREATHE)
singlemotor.beep(frequency=660, count=2)

# Try next: motor_set_acceleration(), motor_set_end_state(), motor_run_to_relative_position()
#           help(le.SingleMotor) lists everything.

singlemotor.disconnect()
exit(0)
