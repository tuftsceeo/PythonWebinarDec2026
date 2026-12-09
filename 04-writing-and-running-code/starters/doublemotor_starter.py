# doublemotor_starter.py
# A starter program for the LEGO Education Double Motor (two motors + a motion sensor/IMU).
# Build a simple car with it first: these commands drive and turn!
#
# Run it:   python doublemotor_starter.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4 starter files

import legoeducation as le
import time

# Connection Card (optional): set these to your card, or leave as None for "first found"
card_color = None      # e.g. le.LEGO_COLOR_AZURE
card_serial = None     # e.g. '3683'

doublemotor = le.DoubleMotor()
doublemotor.connect(card_color=card_color, card_serial=card_serial)

if not doublemotor.connected:
    print('Error connecting to Double Motor.')
    exit(1)

# --- Driving: both motors together ("movement_" functions) ------------------
doublemotor.imu_reset_yaw_axis()                          # current heading = 0
doublemotor.movement_move_for_time(1000, speed=40)        # forward for 1 second
doublemotor.movement_turn_for_degrees(90, direction=le.MOVEMENT_TURN_DIRECTION_RIGHT)
doublemotor.movement_move_for_degrees(360, direction=le.MOVEMENT_MOVE_DIRECTION_BACKWARD)
doublemotor.movement_move_tank_for_degrees(360, speed_left=20, speed_right=60)   # a curve

# --- One motor at a time ("motor_" functions + le.MOTOR_LEFT / le.MOTOR_RIGHT) --
doublemotor.motor_run_for_degrees(180, motor=le.MOTOR_LEFT)
doublemotor.motor_run_for_degrees(180, motor=le.MOTOR_RIGHT)

# --- Reading data: motors and the motion sensor (IMU) -----------------------
for i in range(20):                                       # 2 seconds
    left = doublemotor.motor[le.MOTOR_LEFT].position
    right = doublemotor.motor[le.MOTOR_RIGHT].position
    imu = doublemotor.imu_device
    print(f'left: {left:6}  right: {right:6}  yaw: {imu.yaw:5}  pitch: {imu.pitch:4}  roll: {imu.roll:4}')
    time.sleep(0.1)

doublemotor.movement_stop()
doublemotor.light_color(le.LEGO_COLOR_BLUE)

# Try next: movement_move_tank(), movement_set_speed(), doublemotor.imu_gesture.gesture
#           help(le.DoubleMotor) lists everything.

doublemotor.disconnect()
exit(0)
