# gui_dashboard.py
# A desktop "control panel" window for a Single Motor, built with tkinter
# (tkinter comes with Python, so there is nothing extra to install).
#   - a slider sets the speed, buttons run and stop the motor
#   - the window shows the motor's live position
#
# Run it:   python gui_dashboard.py      (close the window to quit)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 9 (going further)

import sys
import tkinter as tk

import legoeducation as le

singlemotor = le.SingleMotor()
singlemotor.connect()
if not singlemotor.connected:
    print('Error connecting to Single Motor.')
    exit(1)

window = tk.Tk()
window.title('Single Motor control panel')
window.geometry('360x220')

speed = tk.IntVar(value=50)
position_text = tk.StringVar(value='position: -')

tk.Label(window, text='Speed (%)', font=('Helvetica', 14)).pack(pady=(12, 0))
tk.Scale(window, from_=-100, to=100, orient='horizontal', length=300, variable=speed).pack()


def run():
    singlemotor.motor_run(speed=speed.get())


def stop():
    singlemotor.motor_stop()


buttons = tk.Frame(window)
buttons.pack(pady=8)
tk.Button(buttons, text='Run', width=10, command=run).pack(side='left', padx=6)
tk.Button(buttons, text='Stop', width=10, command=stop).pack(side='left', padx=6)
tk.Label(window, textvariable=position_text, font=('Courier', 16)).pack(pady=8)


def refresh():
    """Update the position label 10 times per second (tkinter's way of looping)."""
    position_text.set(f'position: {singlemotor.motor.position:6} deg')
    window.after(100, refresh)


def close():
    singlemotor.motor_stop()
    singlemotor.disconnect()
    window.destroy()


window.protocol('WM_DELETE_WINDOW', close)
refresh()

if '--selftest' in sys.argv:          # used by the webinar's test tools: click through, then quit
    window.withdraw()
    window.after(300, run)
    window.after(900, stop)
    window.after(1500, close)

window.mainloop()
