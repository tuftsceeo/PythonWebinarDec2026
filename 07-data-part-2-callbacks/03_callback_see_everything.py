# 03_callback_see_everything.py
# What does the hardware actually send? A "generic" callback that handles EVERY kind of
# notification and prints what is inside. Try it with each of the four hardware types.
# (Press the hardware's button, tap the Double Motor, turn a motor by hand...)
#
# Run it:   python 03_callback_see_everything.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 7

# 1. Import the LEGO Education package (and time, to wait while the callback watches)
import legoeducation as le
import time

# 2. Define a variable for the device
hardware = le.DoubleMotor()       # try: le.SingleMotor(), le.ColorSensor(), le.Controller()
SHOW_FIRST = 3                    # print the full details of the first few notifications
WATCH_SECONDS = 5

# 3. Connect
hardware.connect()

# 4. Check the connection
if not hardware.connected:
    print('Error connecting.')
    exit(1)

# 5. Interact: a callback that prints everything, for a few seconds
notifications_seen = 0
counts = {}                       # how many of each kind of item we received


def show_everything(data):
    global notifications_seen
    notifications_seen += 1
    items = le.device_notification_parser(data)
    for item in items:
        kind = type(item).__name__                    # e.g. 'MotorNotification'
        counts[kind] = counts.get(kind, 0) + 1
        if notifications_seen <= SHOW_FIRST:
            fields = {name: value for name, value in vars(item).items() if name != 'header'}
            print(f'  {kind}: {fields}')
    if notifications_seen <= SHOW_FIRST:
        print(f'--- end of notification #{notifications_seen} ({len(items)} items) ---')


hardware.set_notification_callback(show_everything)
time.sleep(WATCH_SECONDS)
hardware.set_notification_callback(None)

print(f'\nIn {WATCH_SECONDS} seconds: {notifications_seen} notifications arrived, containing:')
for kind, count in sorted(counts.items()):
    print(f'  {count:4} x {kind}')

# A tidy way to react to specific kinds of item, in a real program:
#
#   def on_data(data):
#       for item in le.device_notification_parser(data):
#           if isinstance(item, le.MotorNotification):        ...  # item.position, item.speed, ...
#           elif isinstance(item, le.ImuGestureNotification):  ...  # item.gesture == le.MOTION_GESTURE_TAPPED
#           elif isinstance(item, le.ButtonStateNotification): ...  # item.state == le.BUTTON_STATE_PRESSED
#           elif isinstance(item, le.InfoDeviceNotification):  ...  # item.batteryLevel

# 6. Disconnect
hardware.disconnect()
exit(0)
