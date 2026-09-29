#!/usr/bin/env bash
# Runs a Pybricks script on LEGO SPIKE Prime over Bluetooth (BLE)
# Usage:
#   ./run_ble.sh <filename.py> [hub_name]
#   ./run_ble.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -f "$SCRIPT_DIR/.venv/bin/python" ]; then
    "$SCRIPT_DIR/.venv/bin/python" "$SCRIPT_DIR/robot.py" run-ble "$@"
else
    python3 "$SCRIPT_DIR/robot.py" run-ble "$@"
fi
