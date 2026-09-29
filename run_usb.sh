#!/usr/bin/env bash
# Runs a Pybricks script on LEGO SPIKE Prime over USB Cable
# Usage:
#   ./run_usb.sh <filename.py>
#   ./run_usb.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -f "$SCRIPT_DIR/.venv/bin/python" ]; then
    "$SCRIPT_DIR/.venv/bin/python" "$SCRIPT_DIR/robot.py" run-usb "$@"
else
    python3 "$SCRIPT_DIR/robot.py" run-usb "$@"
fi
