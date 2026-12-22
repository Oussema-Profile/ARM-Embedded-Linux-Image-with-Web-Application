"""Runs the overlay scripts on a Linux host and checks their output."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS = ROOT / "overlay" / "var" / "www" / "cgi-bin" / "status.sh"
SIMULATOR = ROOT / "overlay" / "usr" / "bin" / "sensor_simulator.py"


def test_status_cgi_returns_json():
    out = subprocess.run(["sh", str(STATUS)], capture_output=True, timeout=10).stdout
    header, body = out.split(b"\r\n\r\n", 1)
    assert header == b"Content-Type: application/json"
    data = json.loads(body)
    assert 0 <= data["cpu_usage_percent"] <= 100
    assert 0 <= data["memory_usage_percent"] <= 100
    assert data["memory_available_kb"] <= data["memory_total_kb"]
    assert data["uptime_seconds"] > 0


def test_sensor_simulator_writes_flagged_simulated_data(tmp_path):
    target = tmp_path / "sensors.json"
    process = subprocess.Popen([sys.executable, str(SIMULATOR)],
                               env=dict(os.environ, SENSOR_OUTPUT=str(target)),
                               stdout=subprocess.DEVNULL)
    try:
        for _ in range(50):
            if target.exists():
                break
            time.sleep(0.1)
        data = json.loads(target.read_text())
    finally:
        process.terminate()
    assert data["simulation"] is True
    assert 15.0 <= data["temperature_c"] <= 40.0
    assert 5.0 <= data["distance_cm"] <= 150.0
    assert 0.0 <= data["battery_percent"] <= 100.0
