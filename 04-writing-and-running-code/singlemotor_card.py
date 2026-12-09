# singlemotor_card.py
# Connect to ONE SPECIFIC Single Motor by using its Connection Card.
#
# Why? In a classroom full of hardware (or a project with two Single Motors),
# connect() on its own grabs whichever motor it finds first.
# The card color + serial number make sure you get YOUR motor.
#
# Run it:   python singlemotor_card.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4

import legoeducation as le

# CHANGE THESE to match your Connection Card (color + the number printed on it).
# Card colors: GREEN, BLUE, RED, ORANGE, YELLOW, AZURE, PURPLE, MAGENTA
# Tip: keep the quotes around the number, so a serial like '0049' keeps its zeros.
# (Set both to None to connect to the first Single Motor found instead.)
card_color = le.LEGO_COLOR_GREEN
card_serial = '0101'

singlemotor = le.SingleMotor()
singlemotor.connect(card_color=card_color, card_serial=card_serial)

if not singlemotor.connected:
    print('Error connecting to Single Motor. Check the card color and serial number.')
    exit(1)

# Prove it's the right one: light up in the card's color and beep
singlemotor.light_color(card_color)
singlemotor.beep()

# Some motor moves (look up more in the documentation)
singlemotor.motor_run_for_degrees(360)                    # clockwise, one rotation
singlemotor.motor_run_for_degrees(180, direction=le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE, speed=100)
singlemotor.motor_run_for_time(1000, speed=30)            # time is in milliseconds: 1000 ms = 1 s
singlemotor.motor_run_to_absolute_position(0)             # go back to the motor's "zero" mark

print(f'Motor position is now {singlemotor.motor.position} degrees')

singlemotor.disconnect()
exit(0)
