# singlemotor.py
# The same six steps we typed into the Python interpreter, saved as a program.
#
# Run it with the "Run Python File" button (top-right triangle in VS Code),
# or type this in the terminal:   python singlemotor.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4

# 1. Import the LEGO Education package, with the short nickname "le"
import legoeducation as le

# 2. Make a variable for the piece of hardware
singlemotor = le.SingleMotor()

# 3. Connect (to the FIRST Single Motor that is found)
singlemotor.connect()

# 4. Check that connecting worked
if not singlemotor.connected:
    print('Error connecting to Single Motor.')
    exit(1)  # stop here: something went wrong

# 5. Do something with the hardware
singlemotor.motor_run_for_degrees(360)  # one full rotation

# 6. Disconnect (the motor goes back to broadcasting, ready to connect again)
singlemotor.disconnect()
exit(0)  # everything worked
