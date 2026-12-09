# classroom_roll_call.py
# EXTRA FOR TEACHERS (advanced): "Which LEGO Education devices are broadcasting in this room?"
# Lists every device nearby with its type, Connection Card color + serial number,
# and signal strength. Handy for sorting out a classroom before a lesson.
#
# NOTE: this does NOT use the legoeducation package's public functions. It talks to
# Bluetooth directly with "bleak" (installed automatically with legoeducation) and
# decodes the same advertisement data that legoeducation uses internally.
# UNTESTED ON REAL HARDWARE AT THE TIME OF WRITING - verify before relying on it.
#
# Run it:   python classroom_roll_call.py          (scans for 5 seconds)
#           python classroom_roll_call.py 10       (scans for 10 seconds)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 4 (extra)

import asyncio
import sys

from bleak import BleakScanner
import legoeducation as le

LEGO_SERVICE_UUID = '0000fd02-0000-1000-8000-00805f9b34fb'  # LEGO Education hardware service
LEGO_COMPANY_ID = 0x0397                                     # LEGO's Bluetooth company ID

DEVICE_TYPES = {
    le.PRODUCT_GROUP_DEVICE_SINGLE_MOTOR: 'Single Motor',
    le.PRODUCT_GROUP_DEVICE_DOUBLE_MOTOR: 'Double Motor',
    le.PRODUCT_GROUP_DEVICE_COLOR_SENSOR: 'Color Sensor',
    le.PRODUCT_GROUP_DEVICE_CONTROLLER: 'Controller',
}

# The hardware reports card colors with the firmware's numbers; convert to le.LEGO_COLOR_* names.
FIRMWARE_CARD_COLORS = {1: 'MAGENTA', 2: 'PURPLE', 3: 'BLUE', 4: 'AZURE', 6: 'GREEN', 7: 'YELLOW', 8: 'ORANGE', 9: 'RED'}


def decode(advertisement):
    """Return (device type, card color, card serial) from LEGO advertisement data, or None."""
    data = advertisement.manufacturer_data.get(LEGO_COMPANY_ID)
    if data is None or len(data) < 5:
        return None
    product_id = (data[0] << 8) | data[1]
    card_color = FIRMWARE_CARD_COLORS.get(data[2], f'unknown ({data[2]})')
    card_serial = data[3] | (data[4] << 8)
    return DEVICE_TYPES.get(product_id, f'unknown ({product_id})'), card_color, f'{card_serial:04d}'


async def roll_call(seconds):
    print(f'Listening for LEGO Education hardware for {seconds} seconds...')
    results = await BleakScanner.discover(timeout=seconds, return_adv=True, service_uuids=[LEGO_SERVICE_UUID])
    rows = []
    for device, advertisement in results.values():
        decoded = decode(advertisement)
        if decoded:
            rows.append((*decoded, advertisement.rssi, device.name or '?'))
    if not rows:
        print('No LEGO Education hardware found.')
        return
    rows.sort()
    print(f'\n{"Type":14} {"Card":10} {"Serial":7} {"Signal":>7}  Name')
    for device_type, color, serial, rssi, name in rows:
        print(f'{device_type:14} {color:10} {serial:7} {rssi:>4} dBm  {name}')
    print(f'\n{len(rows)} device(s). Signal closer to 0 dBm = closer to this computer.')


if __name__ == '__main__':
    scan_seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 5
    asyncio.run(roll_call(scan_seconds))
