# search_and_select.py
# ADVANCED (optional): list ALL the hardware of one type that is broadcasting nearby,
# then choose which one to connect to.
#
# Most of the time you don't need this: connect() (first found) or
# connect(card_color=..., card_serial=...) (a specific card) is simpler.
# search() is handy for "what's out there?" and for building your own menus.
#
# Run it:   python search_and_select.py
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4

import legoeducation as le

# Which type of hardware to look for? Try le.DoubleMotor(), le.ColorSensor(), le.Controller()
hardware = le.SingleMotor()
SEARCH_SECONDS = 5

# search() can also filter, for example:
#   hardware.search(timeout=5, card_color=le.LEGO_COLOR_AZURE)
print(f'Searching for {SEARCH_SECONDS} seconds...')
found = hardware.search(timeout=SEARCH_SECONDS)

if not found:
    print('Nothing found. Is the hardware on and broadcasting?')
    exit(1)

print(f'Found {len(found)}:')
for number, device in enumerate(found, start=1):
    print(f'  {number}: {device.name}   (address: {device.address})')

choice = input('Type a number and press Enter (or just press Enter to quit): ').strip()
if not choice.isdigit() or not 1 <= int(choice) <= len(found):
    print('No valid choice made. Bye!')
    exit(0)

chosen = found[int(choice) - 1]
hardware.connect(device=chosen)   # connect to exactly the one we picked

if not hardware.connected:
    print('Could not connect to that one. Try again?')
    exit(1)

# Make it easy to spot in a room full of hardware: light it up and beep
print(f'Connected to {chosen.name}. Look for the one that is lit up and beeping!')
hardware.light_color(le.LEGO_COLOR_MAGENTA, pattern=le.LIGHT_PATTERN_BREATHE)
hardware.beep(pattern=le.SOUND_PATTERN_BEEP_UP_MIDDLE_DOWN)

hardware.disconnect()
exit(0)
