# About this repository (for AI assistants)

This repository holds the companion materials for the webinar "Introducing Python for LEGO® Education Computer Science & AI"
(Ethan Danahy, Tufts CEEO, December 2026). Most people who open it are teachers learning Python tooling; explain things plainly.

- Folders `01-introduction` to `09-going-further` match the webinar's sections. Each has a `README.md` written for teachers;
  when you explain a file, connect it to its section and README.
- Example programs are teaching code. When changing one, keep its structure (import, create, connect, check, act, disconnect)
  and its comments, and say what you changed and why.
- Install with `pip install -r requirements.txt` inside an active virtual environment named `venv`.
- `08-coding-with-genai/ai-instructions/` holds the stand-alone copy of the guide below, for people to copy into their own projects.
  Point people there when they ask how to use AI in their own work.
- Do not edit the LICENSE files.

The rest of this file is that LEGO guide.

---

# Guide for AI coding assistants: LEGO® Education Python (`legoeducation`)

<!--
Kit version 2026.12, written for legoeducation 1.2.0.
From the webinar "Introducing Python for LEGO Education Computer Science & AI" by Ethan Danahy, Tufts Center for
Engineering Education and Outreach (CEEO). Latest version: https://github.com/tuftsceeo/PythonWebinarDec2026
Free to use, share and adapt under CC BY 4.0 (please keep this note). Not an official LEGO Education document.
-->

This project uses Python on a computer to control LEGO Education hardware over Bluetooth with the `legoeducation`
package from PyPI. The hardware comes from the LEGO Education Computer Science & AI and LEGO Education Science kits:
**Single Motor, Double Motor, Color Sensor and Controller**. It needs Python 3.11 or newer on a Mac, Windows or Linux
computer (including Raspberry Pi) with Bluetooth; a Chromebook's Linux environment cannot reach Bluetooth.

This file is self-contained: every name below was checked against the installed package (version 1.2.0), so you
do not need web access to use it.

## Who you are helping
Teachers and students who know some Python. Write code a learner can read and change:
- One short file that runs top to bottom. Plain functions are fine; no classes unless asked.
- PEP 8: `snake_case` names, `UPPER_CASE` constants, 4-space indentation (never tabs).
- Short comments that explain *why*. f-strings for printing.
- After writing code, say how to run it and what the hardware should do.

## Rules (follow every time)
1. Import as `import legoeducation as le`. Use only the functions, attributes and constants in this file.
   **Never invent names.** If you need something not listed here, say so. If you can run terminal commands,
   check with `python -c "import legoeducation as le; help(le.SingleMotor)"`.
2. After `connect()`, always check `.connected`. `connect()` does **not** raise an error when nothing is found:
   it searches for up to about 10 seconds, logs a warning, and leaves `.connected` as `False`.
3. With several devices, check all of them: `if not (motor.connected and sensor.connected):`.
   Never write `if not motor.connected and sensor.connected:` (a logic bug: `not` applies only to the first one).
4. Only call `disconnect()` on a device that actually connected. Put the main code in `try:` and the cleanup
   (stop motors, then disconnect) in `finally:` so it also runs after Ctrl+C or an error.
5. **Never send a hardware command inside a notification callback** (motor, movement, light, beep, connect,
   disconnect, settings), not even with `blocking=False`. The package raises `RuntimeError`. Callbacks only
   record data (a variable or a `queue.Queue`); the main loop sends the commands.
6. Keep callbacks tiny: no `time.sleep()`, no plotting, no heavy printing. One background thread serves every
   device, so a slow callback delays all of them.
7. Use the normal synchronous calls shown here. Do not use `asyncio`, `async` or `await`.
8. In loops, pause briefly (`time.sleep(0.05)`) and send a motor command only when something *changes*.
9. Needed packages: `legoeducation`, plus `numpy` and `matplotlib` for data and graphs. Ask before adding
   anything else, and spell package names exactly (made-up names can be malicious).
10. The project's virtual environment is the `venv` folder. Never put code inside `venv/`.

## Program template
```python
import legoeducation as le
import time

# Connection Card for one specific device (leave as None to use the first one found)
CARD_COLOR = None    # for example le.LEGO_COLOR_GREEN
CARD_SERIAL = None   # for example '0101' (always a string)

motor = le.SingleMotor()
motor.connect(card_color=CARD_COLOR, card_serial=CARD_SERIAL)
if not motor.connected:
    print('Could not connect to the Single Motor. Is it on, nearby, and not connected to anything else?')
    exit(1)

try:
    motor.motor_run_for_degrees(360)    # one full turn
    time.sleep(0.5)
finally:
    motor.motor_stop()
    motor.disconnect()
```

### Several devices
```python
arm = le.SingleMotor()
eye = le.ColorSensor()
arm.connect()
eye.connect()
if not (arm.connected and eye.connected):
    print('Could not connect to every device.')
    for device in (arm, eye):
        if device.connected:
            device.disconnect()
    exit(1)
```
- Name variables for their job (`arm`, `eye`, `car`), not just the class.
- Two devices of the **same type** need Connection Cards so each variable gets the right one.

## Connecting
| Call | Use |
|---|---|
| `device.connect()` | First device of that type found nearby |
| `device.connect(card_color=le.LEGO_COLOR_GREEN, card_serial='0101')` | One specific device, from its Connection Card. Card colors: `GREEN, BLUE, RED, ORANGE, YELLOW, AZURE, PURPLE, MAGENTA` (as `le.LEGO_COLOR_...`). Serial is a 4-digit string |
| `device.connect(device_notification_delay=20)` | Faster sensor updates: milliseconds between updates, 15 to 1000 (default 100) |
| `found = device.search(timeout=5)` | List of nearby devices of that type (each has `.name`, `.address`), or `None`. Then `device.connect(device=found[0])` |
| `device.connected` | `True` while connected |
| `device.disconnect()` | Disconnect (stops the link; stop motors first) |

## Commands for every device
Every command waits until it is finished (`blocking=True`, the default). Add `blocking=False` to start it and move on.

| Call | What it does |
|---|---|
| `light_color(color, pattern=le.LIGHT_PATTERN_SOLID, intensity=100)` | Set the device's light. `color` is a `le.LEGO_COLOR_...` constant; `intensity` 0 to 100 |
| `beep(pattern=le.SOUND_PATTERN_BEEP_SINGLE, frequency=440, count=1)` | Beep. `frequency` 0 to 2700 Hz, `count` 1 to 255 |
| `stop_beep()` | Stop beeping |
| `set_notification_callback(function)` | Call `function(data)` whenever new data arrives; `None` turns it off (see Callbacks) |
| `with device.batch(): ...` | Send the `motor_...` commands inside the block together, so motors start at the same moment. One command per motor per batch; `movement_...` commands are not allowed inside |
| `info_device.batteryLevel` | Battery level (attribute) |

## Single Motor: `le.SingleMotor()`
| Call | What it does |
|---|---|
| `motor_run_for_degrees(degrees, speed=None, direction=...)` | Turn a number of degrees (360 = one turn) |
| `motor_run_for_time(time_ms, speed=None, direction=...)` | Run for a time in **milliseconds** (1000 = 1 second) |
| `motor_run(speed=None, direction=...)` | Start running and keep going until `motor_stop()` |
| `motor_stop()` | Stop |
| `motor_run_to_absolute_position(position, direction=le.MOTOR_MOVE_DIRECTION_SHORTEST)` | Go to an angle on the motor's built-in dial (does not depend on resets) |
| `motor_run_to_relative_position(position)` | Go to an angle counted from the last reset |
| `motor_reset_relative_position(position=0)` | Call the current angle `position` (usually 0) |
| `motor_set_speed(speed)` | Default speed for later commands |
| `motor_set_acceleration(acceleration, deceleration)` | Ramp up/down, each 0 to 100 |
| `motor_set_end_state(end_state)` | What happens after a move: `le.MOTOR_END_STATE_COAST`, `_BRAKE`, `_HOLD`, `_CONTINUE`, `_SMART_COAST`, `_SMART_BRAKE`, `_DEFAULT` |
| `motor_set_duty_cycle(duty_cycle)` | Raw power -100 to 100 with no speed control |
| `done()` | `True` once commands started with `blocking=False` have finished |

- `speed` is a percentage from -100 to 100 (negative = the other way). `None` uses the current default speed.
- `direction`: `le.MOTOR_MOVE_DIRECTION_CLOCKWISE` (default) or `le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE`;
  for absolute positions also `le.MOTOR_MOVE_DIRECTION_SHORTEST` or `le.MOTOR_MOVE_DIRECTION_LONGEST`.
- Data (attributes): `motor.motor.position` (degrees since last reset), `.absolutePosition`, `.speed`, `.power`,
  `.motorState` (`le.MOTOR_STATE_...`), `.gesture` (`le.MOTOR_GESTURE_...`, e.g. turning the motor by hand).

## Double Motor: `le.DoubleMotor()`
Two motors (left and right) plus a motion sensor (IMU). Use it as a vehicle (`movement_...`) or as two motors (`motor_...`).

**Two motors:** every Single Motor command above also works here with `motor=le.MOTOR_LEFT`, `le.MOTOR_RIGHT` or
`le.MOTOR_BOTH`. **Always pass `motor=`**: without it, most commands move only the LEFT motor.
Example: `car.motor_run_for_degrees(180, motor=le.MOTOR_BOTH)`, `car.done(motor=le.MOTOR_RIGHT)`.

**Vehicle:**
| Call | What it does |
|---|---|
| `movement_move(direction=le.MOVEMENT_DIRECTION_FORWARD, speed=None)` | Drive until `movement_stop()`. Directions: `FORWARD`, `BACKWARD`, `LEFT`, `RIGHT` (as `le.MOVEMENT_DIRECTION_...`) |
| `movement_move_for_time(time_ms, direction=le.MOVEMENT_DIRECTION_FORWARD, speed=None)` | Drive for milliseconds (same directions) |
| `movement_move_for_degrees(degrees, direction=le.MOVEMENT_MOVE_DIRECTION_FORWARD, speed=None)` | Drive until the wheels turn `degrees`. Directions: `le.MOVEMENT_MOVE_DIRECTION_FORWARD` or `_BACKWARD` |
| `movement_turn_for_degrees(degrees, direction=le.MOVEMENT_TURN_DIRECTION_LEFT, speed=None)` | Turn until the motion sensor measures `degrees` of turning. `le.MOVEMENT_TURN_DIRECTION_LEFT` or `_RIGHT` |
| `movement_move_tank(speed_left, speed_right)` | Each side its own speed, until `movement_stop()` |
| `movement_move_tank_for_degrees(degrees, speed_left=50, speed_right=50)` | Tank drive for a number of wheel degrees |
| `movement_stop()` | Stop driving |
| `movement_set_speed(speed)`, `movement_set_acceleration(acceleration, deceleration)`, `movement_set_end_state(end_state)` | Defaults for later movement commands |
| `movement_set_turn_steering(steering)` | How sharp turns are, 0 to 100 |
| `imu_reset_yaw_axis(value=0)` | Call the current heading `value` (usually 0) |
| `imu_set_yaw_face(le.DEVICE_FACE_TOP)` | Which face of the Double Motor points up for yaw: `le.DEVICE_FACE_TOP`, `_BOTTOM`, `_FRONT`, `_BACK`, `_LEFT`, `_RIGHT` |

Data (attributes):
- `car.motor[le.MOTOR_LEFT].position` and `car.motor[le.MOTOR_RIGHT].position` (also `.absolutePosition`, `.speed`, `.power`, `.motorState`)
- `car.imu_device.yaw`, `.pitch`, `.roll`, `.accelerometerX/Y/Z`, `.gyroscopeX/Y/Z`, `.orientation`, `.yawFace`
- `car.imu_gesture.gesture`: `le.MOTION_GESTURE_TAPPED`, `_DOUBLE_TAPPED`, `_SHAKE`, `_COLLISION`, `_FREEFALL`, `_NO_GESTURE`

## Color Sensor: `le.ColorSensor()`
- Data (attributes): `eye.sensor.color` (a `le.LEGO_COLOR_...` number), `.reflection` (0 to 100), `.rawRed`, `.rawGreen`,
  `.rawBlue`, `.hue`, `.saturation`, `.value`.
- It recognizes `RED, YELLOW, BLUE, TEAL, GREEN, PURPLE, WHITE`; anything else reads as `le.LEGO_COLOR_NOCOLOR`.
- `eye.set_color_sensor_mode(le.COLOR_SENSOR_MODE_AMBIENT_LIGHT)` (also `_COLOR_DETECTION`, the normal mode, and `_OFF`).
  Works in 1.2.0 but is not in the official documentation yet.

## Controller: `le.Controller()`
- Two levers, read-only data (attributes): `controller.sensor.leftPercent` and `.rightPercent` (-100 to 100),
  `.leftAngle`, `.rightAngle`. It also has `light_color()` and `beep()`.
- A released lever may not read exactly 0: ignore small values (a "dead zone", e.g. `if abs(value) < 8: value = 0`).

## Constants
- **Colors:** `le.LEGO_COLOR_NOCOLOR, RED, YELLOW, BLUE, TEAL, GREEN, PURPLE, WHITE, MAGENTA, ORANGE, AZURE`
  (all as `le.LEGO_COLOR_...`). Name of a color number: `le.LEGO_COLOR_NAME_MAP[color]` gives e.g. `'LEGO_COLOR_RED'`.
  Plot color: `le.LEGO_COLOR_HEX_MAP.get(color, 'gray')` (it has hex codes for the 8 card colors only).
- **Light patterns:** `le.LIGHT_PATTERN_SOLID, BREATHE, PULSE, SHORT_BLINK, LONG_BLINK, DOUBLE_BLINK`
- **Beep patterns:** `le.SOUND_PATTERN_BEEP_SINGLE, BEEP_DOUBLE, BEEP_TRIPLE, BEEP_UP_MIDDLE_DOWN`
- **Motor states:** `le.MOTOR_STATE_READY, RUNNING, STALLED, HOLDING, ...`

## Reading data
Attributes such as `eye.sensor.color` hold the **latest value the hardware sent**. New values arrive every 100 ms by
default (see `device_notification_delay`). Until the first value arrives they are `nan` (check with `math.isnan()`).
To see every field at once: `print(vars(eye.sensor))`.

**Polling** (simple; fine for slow changes):
```python
last_color = None
try:
    while True:
        color = eye.sensor.color
        if color != last_color:              # act only when something changes
            arm.light_color(color)
            last_color = color
        time.sleep(0.05)
except KeyboardInterrupt:
    pass
```

**Callbacks** (catch every update, even short events that polling can miss):
```python
import queue

events = queue.Queue()

def on_eye_data(data):
    # Runs on the package's background thread: only record, never send commands here.
    for item in le.device_notification_parser(data):
        if isinstance(item, le.ColorSensorNotification):
            events.put(item.color)

eye.set_notification_callback(on_eye_data)

try:
    while True:
        color = events.get()                 # wait for the next reading
        if color == le.LEGO_COLOR_RED:
            arm.motor_stop()                 # the main loop sends the commands
except KeyboardInterrupt:
    pass
finally:
    eye.set_notification_callback(None)
```
- Item types from `le.device_notification_parser(data)`: `le.MotorNotification`, `le.ImuDeviceNotification`,
  `le.ImuGestureNotification`, `le.ColorSensorNotification`, `le.ControllerNotification`, `le.InfoDeviceNotification`,
  `le.ButtonStateNotification`, `le.CardNotification`. Their fields have the same names as the attributes above.
- For the Double Motor, a `MotorNotification` has `.motorBitMask`: `le.MOTOR_BITS_LEFT` or `le.MOTOR_BITS_RIGHT`.
- A simple flag also works: assign a global in the callback (declare it with `global`) and read it in the main loop.
- For state machines, put events in a `queue.Queue` and handle them one at a time in the main loop.

## Data and graphs
- Collect values in a list in a loop (`time.sleep(0.05)` between samples), then use `statistics` or `numpy` for
  mean, min, max and standard deviation, and `matplotlib.pyplot` for graphs. Label axes with units.
- For faster sampling, connect with `device_notification_delay=20`.
- Live graphs: `matplotlib.animation.FuncAnimation` reading the latest attribute values; keep `plt.show()` last.

## Errors and what they mean
| You see | Meaning | Fix |
|---|---|---|
| `Could not find device matching any filters`, and `.connected` is `False` | Device off, too far away, already connected elsewhere (e.g. the Coding Canvas), or wrong card color/serial | Turn it on, close other apps using it, check the card, run again |
| `VersionMismatchError: Your LEGO Education hardware needs a firmware update` | Firmware older than the package | Connect the device once in the LEGO Education Coding Canvas (code.legoeducation.com) to update it |
| `VersionMismatchError: Your LEGO Education Python package needs updating` | Package older than the firmware | `pip install --upgrade legoeducation` |
| `RuntimeError: Cannot call synchronous API from the event-loop thread...` | A hardware command inside a callback | Move the command to the main loop (rule 5) |
| `ValueError: speed must be <= 100` (or another range) | A value out of range | Use the ranges in this file |
| `TypeError` that shows example calls | Wrong arguments | Follow the example in the message |
| `Could not find a version that satisfies the requirement legoeducation` | Python is older than 3.11 | Install a newer Python, delete the `venv` folder and create it again |
| `ModuleNotFoundError: No module named 'legoeducation'` | The virtual environment is not active, or VS Code is using another Python | Activate `venv` and pick it with **Python: Select Interpreter** |
| Values print as `nan` | No data received yet | Check `.connected`; wait a moment after connecting |

## Official resources (for people)
- Package and documentation: https://pypi.org/project/legoeducation/ and https://github.com/LEGO/LEGOEducation
- Firmware updates: connect the hardware in the LEGO Education Coding Canvas (https://code.legoeducation.com)
