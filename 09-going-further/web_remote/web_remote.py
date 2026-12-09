# web_remote.py
# A two-sided remote control for a Double Motor, in a web page! Python runs a tiny web server on your
# computer. The page has a column for each side (forward, stop, back, and a speed slider). Each button
# press is sent to Python, which drives the motors.
#
#   browser (buttons)  --HTTP-->  this Python program  --Bluetooth-->  Double Motor
#
# Build: the robot from the LEGO Education lesson "Strike a Pose" (3-5, lesson B128): each side spins
#        one arm. https://teach.legoeducation.com/en-us/computer-science/lesson/strike-a-pose
#        On a Double Motor car it's "tank steering": both forward drives, opposite ways spins on the spot.
#
# Uses only built-in Python modules (plus legoeducation). No extra installs needed.
#
# Run it:   python web_remote.py            then open  http://127.0.0.1:8000  (opens automatically)
#           python web_remote.py --lan      let phones/tablets on the SAME network use it too
#                                           (anyone on that network can - only use on networks you trust)
# Stop it:  press Ctrl+C in the terminal (or the space bar on the page stops both sides)
#
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 9 (going further)

import argparse
import json
import socket
import threading
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import legoeducation as le

PORT = 8000

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LEGO Double Motor remote</title>
<style>
  body { font-family: system-ui, sans-serif; background: #f4f4f4; color: #222; text-align: center; margin: 0; padding: 16px; }
  h1 { font-size: 1.4rem; }
  .sides { display: flex; gap: 24px; justify-content: center; flex-wrap: wrap; }
  section { display: flex; flex-direction: column; gap: 10px; width: 150px; }
  h2 { font-size: 1.1rem; margin: 0; }
  button { font-size: 1.6rem; padding: 10px; border: none; border-radius: 16px; background: #ffd400;
           box-shadow: 0 4px #b39500; user-select: none; -webkit-user-select: none; touch-action: manipulation; }
  button small { font-size: 0.8rem; }
  button.on { background: #00852b; color: white; box-shadow: 0 4px #005a1d; }
  .stop { background: #ccc; box-shadow: 0 4px #999; font-size: 1.1rem; font-weight: bold; }
  #stopBoth { background: #de1a21; color: white; box-shadow: 0 4px #8f1015; margin-top: 20px; font-size: 1.1rem; font-weight: bold; }
  input[type=range] { width: 140px; }
  #status { min-height: 1.5em; color: #555; }
</style>
</head>
<body>
<h1>Double Motor remote</h1>
<div class="sides">
  <section data-side="left">
    <h2>Left side</h2>
    <button data-dir="1">&#9650;<br><small>forward</small></button>
    <button data-dir="0" class="stop">STOP</button>
    <button data-dir="-1">&#9660;<br><small>back</small></button>
    <label>Speed <span>50</span>%<br><input type="range" min="10" max="100" value="50"></label>
  </section>
  <section data-side="right">
    <h2>Right side</h2>
    <button data-dir="1">&#9650;<br><small>forward</small></button>
    <button data-dir="0" class="stop">STOP</button>
    <button data-dir="-1">&#9660;<br><small>back</small></button>
    <label>Speed <span>50</span>%<br><input type="range" min="10" max="100" value="50"></label>
  </section>
</div>
<button id="stopBoth">STOP BOTH (space bar)</button>
<p id="status">Tap forward or back on either side.</p>
<script>
const status = document.getElementById('status');
const dirs = { left: 0, right: 0 };
function highlight(side) {
  document.querySelectorAll(`section[data-side="${side}"] button`).forEach(b =>
    b.classList.toggle('on', dirs[side] !== 0 && Number(b.dataset.dir) === dirs[side]));
}
async function send(side, dir) {
  const speed = side === 'both' ? 0 : document.querySelector(`section[data-side="${side}"] input`).value;
  if (side === 'both') { dirs.left = 0; dirs.right = 0; highlight('left'); highlight('right'); }
  else { dirs[side] = dir; highlight(side); }
  try {
    const reply = await fetch(`/set?side=${side}&dir=${dir}&speed=${speed}`, { method: 'POST' });
    const data = await reply.json();
    status.textContent = data.ok ? `Left: ${data.left}%   Right: ${data.right}%` : 'Error: ' + data.error;
  } catch (e) { status.textContent = 'Lost contact with the Python program.'; }
}
document.querySelectorAll('section').forEach(section => {
  const side = section.dataset.side;
  const slider = section.querySelector('input');
  section.querySelectorAll('button').forEach(b => b.addEventListener('click', () => send(side, Number(b.dataset.dir))));
  slider.addEventListener('input', () => { section.querySelector('label span').textContent = slider.value; });
  slider.addEventListener('change', () => { if (dirs[side] !== 0) send(side, dirs[side]); });  // new speed, same direction
});
document.getElementById('stopBoth').addEventListener('click', () => send('both', 0));
document.addEventListener('keydown', e => { if (e.key === ' ') { send('both', 0); e.preventDefault(); } });
</script>
</body>
</html>
"""

robot = le.DoubleMotor()
speeds = {'left': 0, 'right': 0}     # each side's speed: positive = forward, negative = back, 0 = stopped


def update_motors():
    """Send both sides' speeds to the Double Motor."""
    if speeds['left'] == 0 and speeds['right'] == 0:
        robot.movement_stop()
    else:
        robot.movement_move_tank(speeds['left'], speeds['right'])   # each side its own speed


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type):
        data = body.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if urlparse(self.path).path == '/':
            self._send(200, PAGE, 'text/html; charset=utf-8')
        else:
            self._send(404, 'Not found', 'text/plain')

    def do_POST(self):
        url = urlparse(self.path)
        if url.path != '/set':
            self._send(404, 'Not found', 'text/plain')
            return
        query = parse_qs(url.query)
        side = query.get('side', [''])[0]
        try:
            direction = int(query.get('dir', ['0'])[0])
            speed = max(10, min(100, int(query.get('speed', ['50'])[0])))
        except ValueError:
            direction, speed = 0, 50
        if side not in ('left', 'right', 'both') or direction not in (-1, 0, 1):
            self._send(400, json.dumps({'ok': False, 'error': 'unknown side or direction'}), 'application/json')
            return
        for name in (['left', 'right'] if side == 'both' else [side]):
            speeds[name] = direction * speed
        update_motors()
        self._send(200, json.dumps({'ok': True, **speeds}), 'application/json')

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def lan_address():
    """Best guess at this computer's address on the local network."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(('10.255.255.255', 1))
            return s.getsockname()[0]
        except OSError:
            return '127.0.0.1'


def self_test(server):
    """Used by the webinar's test tools: press some buttons, without a browser."""
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{server.server_address[1]}'
    assert b'Double Motor remote' in urllib.request.urlopen(base + '/').read()
    for side, direction, speed in [('left', 1, 30), ('right', -1, 80), ('left', 0, 30), ('right', 1, 50), ('both', 0, 0)]:
        request = urllib.request.Request(f'{base}/set?side={side}&dir={direction}&speed={speed}', method='POST')
        print(side, direction, '->', json.load(urllib.request.urlopen(request)))
    server.shutdown()


def main():
    parser = argparse.ArgumentParser(description='A two-sided web remote control for a Double Motor.')
    parser.add_argument('--lan', action='store_true', help='allow other devices on this network to connect')
    parser.add_argument('--selftest', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()

    robot.connect()
    if not robot.connected:
        print('Error connecting to Double Motor.')
        exit(1)

    host = '0.0.0.0' if args.lan else '127.0.0.1'
    server = HTTPServer((host, 0 if args.selftest else PORT), Handler)
    try:
        if args.selftest:
            self_test(server)
        else:
            url = f'http://127.0.0.1:{PORT}'
            print(f'Open {url} in your browser (press Ctrl+C here to quit).')
            if args.lan:
                print(f'Other devices on this network can use http://{lan_address()}:{PORT}')
                print('WARNING: anyone on this network can now control your robot.')
            webbrowser.open(url)
            server.serve_forever()
    except KeyboardInterrupt:
        print('\nStopping.')
    finally:
        server.server_close()
        robot.movement_stop()
        robot.disconnect()


if __name__ == '__main__':
    main()
