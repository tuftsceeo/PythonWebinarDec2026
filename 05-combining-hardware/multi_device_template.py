# multi_device_template.py
# A TEMPLATE for any project that uses more than one piece of hardware.
# Copy it, swap in your own devices and names, and fill in step 5 with your project's code.
# It's the same six steps as color_gate.py (the duck gate), with a made-up robot (a claw and an eye)
# standing in for yours.
#
# Run it:   python multi_device_template.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 5

# 1. Import the LEGO Education package (plus anything else you need)
import legoeducation as le
import time

# 2. Define one variable per piece of hardware. Name them for what they DO in your project.
claw = le.SingleMotor()       # opens and closes a gripper
eye = le.ColorSensor()        # looks at the object in front of the robot

# 3. Connect to each one, in turn.
#    With two of the SAME type (e.g. two Single Motors), use Connection Cards so you
#    always know which motor is which:   claw.connect(card_color=le.LEGO_COLOR_RED, card_serial='1234')
claw.connect()
eye.connect()

# 4. Check ALL connections before doing anything, and say which one failed.
#    Careful with the logic! This is a common bug:
#        if not claw.connected and eye.connected:      <- WRONG: means "(claw failed) AND (eye worked)"
#    Either of these is right:
#        if not (claw.connected and eye.connected):    <- "not (both worked)"
#        if not claw.connected or not eye.connected:   <- "claw failed OR eye failed"
if not (claw.connected and eye.connected):
    print('Error connecting to hardware:')
    print(f'  claw (Single Motor): {"OK" if claw.connected else "NOT CONNECTED"}')
    print(f'  eye (Color Sensor):  {"OK" if eye.connected else "NOT CONNECTED"}')
    exit(1)

print(f'claw is {claw.device.name}, eye is {eye.device.name}')

# 5. Interact: YOUR project's code goes here. This example reads one device and acts with another.
for i in range(50):                                       # 5 seconds
    if eye.sensor.color == le.LEGO_COLOR_GREEN:
        claw.motor_run_to_absolute_position(90)           # "open"
    elif eye.sensor.color == le.LEGO_COLOR_RED:
        claw.motor_run_to_absolute_position(0)            # "close"
    time.sleep(0.1)

# 6. Disconnect everything you connected.
claw.disconnect()
eye.disconnect()
exit(0)
