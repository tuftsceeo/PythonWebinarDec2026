# check_setup.py
# A quick "is everything ready?" checklist for using LEGO Education hardware with Python.
#
# Run it from the VS Code terminal, with your virtual environment activated:
#
#     python check_setup.py            check Python, the virtual environment, and packages
#     python check_setup.py --scan     ...and also look for nearby LEGO Education hardware
#     python check_setup.py --online   ...and also ask PyPI whether a newer legoeducation exists
#
# Nothing here changes your computer. It only looks and reports.
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 3: Checking Installation

import argparse
import importlib.metadata
import json
import logging
import platform
import sys
import urllib.request

MIN_PYTHON = (3, 11)  # the legoeducation package requires Python 3.11 or newer
problems = 0


def ok(message):
    print(f'  [ OK ] {message}')


def warn(message):
    print(f'  [WARN] {message}')


def fail(message):
    global problems
    problems += 1
    print(f'  [FAIL] {message}')


def version_tuple(text):
    """Turn '1.2.0' into (1, 2, 0) so versions can be compared."""
    parts = []
    for piece in text.split('.')[:3]:
        digits = ''.join(ch for ch in piece if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts)


def installed_version(package_name):
    try:
        return importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return None


def check_python():
    print('\n1. Python')
    version = sys.version_info
    text = f'{version.major}.{version.minor}.{version.micro}'
    if version[:2] >= MIN_PYTHON:
        ok(f'Python {text} ({platform.system()} {platform.machine()})')
    else:
        fail(f'Python {text} is too old: legoeducation needs {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer')
    print(f'         running from: {sys.executable}')


def check_virtual_environment():
    print('\n2. Virtual environment')
    if sys.prefix != sys.base_prefix:
        ok(f'a virtual environment is active: {sys.prefix}')
    else:
        warn('no virtual environment is active (look for "(venv)" at the start of your terminal prompt)')
        print('         macOS/Linux:  source venv/bin/activate')
        print('         Windows:      venv\\Scripts\\activate')


def check_packages():
    print('\n3. Packages')
    le_version = installed_version('legoeducation')
    if le_version is None:
        fail('legoeducation is NOT installed in this environment.  Fix:  pip install legoeducation')
        return None
    try:
        import legoeducation as le
    except Exception as error:  # installed but cannot import
        fail(f'legoeducation {le_version} is installed but could not be imported: {error}')
        return None
    ok(f'legoeducation {le.__version__} (by {le.__author__})')
    print(f'         installed at: {le.__file__}')
    try:
        from legoeducation.rpc_message import RPC_VERSION
        print(f'         talks to hardware using protocol (RPC) version {RPC_VERSION[0]}.{RPC_VERSION[1]}')
    except ImportError:
        pass

    bleak_version = installed_version('bleak')
    if bleak_version:
        ok(f'bleak {bleak_version} (the Bluetooth library legoeducation uses)')
    else:
        warn('bleak is not installed, so legoeducation cannot use Bluetooth.  Fix:  pip install bleak')

    for optional in ('numpy', 'matplotlib'):
        version = installed_version(optional)
        if version:
            ok(f'{optional} {version} (optional, used in the data sections)')
        else:
            print(f'  [ -- ] {optional} not installed (optional, only needed for the data sections)')
    return le_version


def check_online(le_version):
    print('\n4. Is there a newer legoeducation on PyPI?')
    try:
        with urllib.request.urlopen('https://pypi.org/pypi/legoeducation/json', timeout=10) as response:
            latest = json.load(response)['info']['version']
    except Exception as error:
        warn(f'could not reach pypi.org ({error})')
        return
    if le_version is None:
        print(f'         latest on PyPI: {latest}')
    elif version_tuple(latest) > version_tuple(le_version):
        warn(f'a newer version is available: {latest} (you have {le_version}).  Update:  pip install --upgrade legoeducation')
    else:
        ok(f'you have the latest version ({le_version})')


def scan_for_hardware():
    print('\n5. Looking for LEGO Education hardware (about 3 seconds per type)...')
    import legoeducation as le
    logging.getLogger('legoeducation').setLevel(logging.ERROR)  # hide "could not find" warnings
    hardware_types = [
        ('Single Motor', le.SingleMotor),
        ('Double Motor', le.DoubleMotor),
        ('Color Sensor', le.ColorSensor),
        ('Controller', le.Controller),
    ]
    total = 0
    for label, hardware_class in hardware_types:
        found = hardware_class().search(timeout=3) or []
        total += len(found)
        if found:
            ok(f'{label}: found {len(found)}')
            for device in found:
                print(f'           - {device.name}  ({device.address})')
        else:
            print(f'  [ -- ] {label}: none found')
    if total == 0:
        warn('no hardware found. Is it charged, switched on, and broadcasting? Is Bluetooth on?')


def main():
    parser = argparse.ArgumentParser(description='Check your LEGO Education Python setup.')
    parser.add_argument('--scan', action='store_true', help='also search for nearby hardware')
    parser.add_argument('--online', action='store_true', help='also check PyPI for a newer version')
    args = parser.parse_args()

    print('LEGO Education Python setup check')
    print('=' * 34)
    check_python()
    check_virtual_environment()
    le_version = check_packages()
    if args.online:
        check_online(le_version)
    if args.scan and le_version:
        scan_for_hardware()

    print()
    if problems:
        print(f'Found {problems} problem(s). Fix the [FAIL] lines above, then run this again.')
        exit(1)
    print('All required checks passed. You are ready to go!')
    exit(0)


if __name__ == '__main__':
    main()
