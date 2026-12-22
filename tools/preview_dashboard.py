#!/usr/bin/env python3
"""Preview the dashboard on a Linux development machine, without building the image.

It serves overlay/var/www, runs overlay/var/www/cgi-bin/status.sh for
/cgi-bin/status.sh, and runs the sensor simulator, writing sensors.json to a
temporary folder. The values shown are those of the machine running this
script, not of the QEMU guest.

Usage: python3 tools/preview_dashboard.py [--port 8080]
"""
import argparse
import os
import subprocess
import sys
import tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WWW = ROOT / "overlay" / "var" / "www"
SIMULATOR = ROOT / "overlay" / "usr" / "bin" / "sensor_simulator.py"


def make_handler(sensor_dir: Path):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(WWW), **kwargs)

        def do_GET(self):
            path = self.path.split("?", 1)[0]
            if path == "/cgi-bin/status.sh":
                result = subprocess.run(["sh", str(WWW / "cgi-bin" / "status.sh")],
                                        capture_output=True, timeout=10)
                # Drop the CGI header block, as lighttpd does.
                body = result.stdout.split(b"\r\n\r\n", 1)[-1]
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif path == "/sensors.json":
                try:
                    body = (sensor_dir / "sensors.json").read_bytes()
                except FileNotFoundError:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                super().do_GET()

        def log_message(self, *args):
            pass

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, SENSOR_OUTPUT=str(Path(tmp) / "sensors.json"))
        simulator = subprocess.Popen([sys.executable, str(SIMULATOR)], env=env,
                                     stdout=subprocess.DEVNULL)
        server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(Path(tmp)))
        print(f"Dashboard preview on http://127.0.0.1:{args.port}  (Ctrl+C to stop)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            simulator.terminate()


if __name__ == "__main__":
    main()
