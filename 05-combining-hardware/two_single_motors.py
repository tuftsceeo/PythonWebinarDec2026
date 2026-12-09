# two_single_motors.py
# Two of the SAME kind of hardware in one program: telling them apart with Connection Cards.
# Example project: a robot arm with an "arm" motor (up/down) and a "claw" motor (open/close).
#
# Run it:   python two_single_motors.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 5

# 1. Import the LEGO Education package (and time, for short pauses)
import legoeducation as le
import time

# Settings
# CHANGE THESE to your two Connection Cards. (With None, each just connects to the first
# Single Motor found - it works, but you can't be sure which motor is the arm!)
ARM_CARD = (le.LEGO_COLOR_GREEN, '0101')     # (card color, card serial)
CLAW_CARD = (le.LEGO_COLOR_BLUE, '0202')

# 2. Define one variable per device. Two of the same type, so the names say which motor is which.
arm = le.SingleMotor()
claw = le.SingleMotor()

# 3. Connect to each one, picked by its Connection Card
arm.connect(card_color=ARM_CARD[0], card_serial=ARM_CARD[1])
claw.connect(card_color=CLAW_CARD[0], card_serial=CLAW_CARD[1])

# 4. Check both connections, and say which one failed
if not (arm.connected and claw.connected):
    print(f'arm connected: {arm.connected}, claw connected: {claw.connected}')
    print('Check that both motors are on, and that the card colors/serials match.')
    exit(1)

# 5. Interact
# Each motor shows its own card color, so you can see which is which
arm.light_color(ARM_CARD[0])
claw.light_color(CLAW_CARD[0])

# One at a time (each command finishes before the next starts)
arm.motor_run_for_degrees(90)                    # arm down
claw.motor_run_for_degrees(120)                  # claw closes
arm.motor_run_for_degrees(90, direction=le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE)   # arm up

# Both at the same time: blocking=False means "start it, but don't wait for it to finish"
# (put it down and let go: the arm lowers slowly while the claw opens)
arm.motor_run_for_degrees(90, speed=30, blocking=False)
claw.motor_run_for_degrees(120, direction=le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE)  # waits
while not arm.done():                            # now wait for the arm to finish too
    time.sleep(0.05)

print('Done!')

# 6. Disconnect each device you connected
arm.disconnect()
claw.disconnect()
exit(0)
