#!/usr/bin/env bash
# Compiles and validates a Pybricks script for syntax errors
# Usage:
#   ./compile.sh <filename.py>
#   ./compile.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -f "$SCRIPT_DIR/.venv/bin/python" ]; then
    "$SCRIPT_DIR/.venv/bin/python" "$SCRIPT_DIR/robot.py" compile "$@"
else
    python3 "$SCRIPT_DIR/robot.py" compile "$@"
fi
