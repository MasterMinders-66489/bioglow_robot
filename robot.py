#!/usr/bin/env python3
"""
Cross-platform helper script for LEGO SPIKE Prime / Pybricks robots.
Runs seamlessly on macOS, Linux, and Windows.
"""

import sys
import os
import shutil
import subprocess
from pathlib import Path

WORKSPACE_DIR = Path(__file__).resolve().parent

def get_pybricksdev_cmd() -> list[str]:
    """Finds the pybricksdev executable in .venv or the system PATH."""
    # Check Windows venv path
    win_venv = WORKSPACE_DIR / ".venv" / "Scripts" / "pybricksdev.exe"
    if win_venv.exists():
        return [str(win_venv)]
    
    # Check Unix (macOS / Linux) venv path
    unix_venv = WORKSPACE_DIR / ".venv" / "bin" / "pybricksdev"
    if unix_venv.exists():
        return [str(unix_venv)]
    
    # Check if python from venv can run module
    win_py = WORKSPACE_DIR / ".venv" / "Scripts" / "python.exe"
    if win_py.exists():
        return [str(win_py), "-m", "pybricksdev"]
    
    unix_py = WORKSPACE_DIR / ".venv" / "bin" / "python"
    if unix_py.exists():
        return [str(unix_py), "-m", "pybricksdev"]

    # Fallback to system PATH
    system_exe = shutil.which("pybricksdev")
    if system_exe:
        return [system_exe]
        
    return ["pybricksdev"]

def find_robot_files():
    """Find all robot python files in the workspace (excluding this runner script)."""
    files = [
        f for f in WORKSPACE_DIR.glob("*.py")
        if f.name not in ("robot.py", "setup.py") and not f.name.startswith(".")
    ]
    return sorted(files, key=lambda f: f.name.lower())

def prompt_select_file():
    """Interactively ask user to select a robot script if none was specified."""
    files = find_robot_files()
    if not files:
        print("❌ Error: No robot python scripts found in workspace.")
        sys.exit(1)
        
    print("\nAvailable robot scripts:")
    for idx, f in enumerate(files, 1):
        print(f"  [{idx}] {f.name}")
    
    print("\nSelect a script by number, or press Ctrl+C to cancel:")
    if not sys.stdin.isatty():
        print(f"Non-interactive terminal detected. Defaulting to '{files[0].name}'.")
        return files[0]

    try:
        choice = input("Choice [1]: ").strip()
        if not choice:
            return files[0]
        idx = int(choice)
        if 1 <= idx <= len(files):
            return files[idx - 1]
        print("Invalid choice, defaulting to option 1.")
        return files[0]
    except (ValueError, KeyboardInterrupt):
        print("\nCancelled.")
        sys.exit(1)

def resolve_target_file(arg_file: str | None) -> Path:
    """Resolves the user-provided file argument or prompts for one."""
    if not arg_file:
        return prompt_select_file()
    
    p = Path(arg_file)
    if not p.is_absolute():
        p = WORKSPACE_DIR / p
    
    # Check if user forgot .py extension
    if not p.exists() and not str(p).endswith(".py"):
        p_with_ext = Path(f"{p}.py")
        if p_with_ext.exists():
            return p_with_ext
            
    if not p.exists():
        print(f"❌ Error: Script '{arg_file}' not found.")
        print("Available scripts:")
        for f in find_robot_files():
            print(f"  - {f.name}")
        sys.exit(1)
        
    return p

def run_command(cmd_args: list[str]) -> int:
    """Executes a command with proper output streaming."""
    try:
        return subprocess.call(cmd_args)
    except FileNotFoundError:
        print(f"❌ Error: Could not execute '{cmd_args[0]}'.")
        print("Please ensure the virtual environment is set up: python3 -m venv .venv && pip install pybricksdev")
        return 1
    except KeyboardInterrupt:
        print("\n⏹️ Disconnected from hub.")
        return 0
def scan_bluetooth_devices():
    """Scans for nearby Pybricks hubs via Bluetooth Low Energy."""
    try:
        import asyncio
        from bleak import BleakScanner
        from pybricksdev.ble import PYBRICKS_SERVICE_UUID
    except ImportError:
        print("⚠️ Bleak or pybricksdev library not found in current environment.")
        print("Run: pip install bleak pybricksdev (or activate .venv)")
        return 1

    async def _scan():
        print("📡 Scanning for Bluetooth devices (8s)...")
        try:
            discovered = await BleakScanner.discover(timeout=8.0, return_adv=True)
        except Exception as e:
            print(f"❌ Bluetooth scan error: {e}")
            return 1

        pybricks_hubs = []
        other_lego = []

        for d, adv in discovered.values():
            uuids = [str(u).lower() for u in (adv.service_uuids or [])]
            name = adv.local_name or d.name or ""
            is_pybricks = (
                PYBRICKS_SERVICE_UUID.lower() in uuids
                or any("c5f50001" in u for u in uuids)
                or "pybrick" in name.lower()
            )
            if is_pybricks:
                pybricks_hubs.append((name or "Pybricks Hub", d.address, adv.rssi))
            elif "lego" in name.lower() or "spike" in name.lower() or any("fd02" in u for u in uuids):
                other_lego.append((name or "LEGO Device", d.address, adv.rssi))

        if pybricks_hubs:
            print(f"\n✅ Found {len(pybricks_hubs)} Pybricks Hub(s):")
            for name, addr, rssi in pybricks_hubs:
                print(f"   • {name} (Signal: {rssi} dBm, Address: {addr})")
            print(f"\nTo run your program on this hub:")
            print(f"   ./run_ble.sh bioglow_bryan.py \"{pybricks_hubs[0][0]}\"")
        else:
            print("\n❌ No Pybricks Hub detected in range.")
            if other_lego:
                print("\nFound other LEGO device(s) (not running Pybricks firmware or not in Pybricks mode):")
                for name, addr, rssi in other_lego:
                    print(f"   • {name} ({addr})")

            print("\n💡 Troubleshooting Checklist:")
            print("   1. Hub Powered On: Press the center button once. Status LED must be ON.")
            print("   2. Bluetooth Advertising: The status light must be pulsing/blinking blue.")
            print("   3. Disconnect Other Apps: Close any browser tabs with code.pybricks.com, or the LEGO app.")
            print("   4. Stop Running Programs: If the hub is already running code, press the center button to stop it.")
            print("   5. USB Cable: You can also connect directly via USB cable:")
            print("      ./run_usb.sh bioglow_bryan.py")

        return 0

    return asyncio.run(_scan())

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        print("""
🤖 BioGlow Pybricks Robot CLI Runner
===================================
Usage:
  python robot.py <command> [file] [options]

Commands:
  run-ble [file] [--name <hub_name>]    Run script on hub via Bluetooth (BLE)
  run-usb [file]                        Run script on hub via USB cable
  compile [file]                        Compile/validate script offline
  devices                               List visible Bluetooth LEGO hubs

Examples:
  python robot.py run-ble bioGlow_lincoln.py
  python robot.py run-ble bioGlow_lincoln.py --name "BioGlow"
  python robot.py run-usb bioGlow_lincoln.py
  python robot.py compile bioGlow_lincoln.py
  python robot.py run-ble                  (Interactive menu to pick script)
""")
        sys.exit(0)

    cmd = sys.argv[1].lower()
    base_cmd = get_pybricksdev_cmd()

    if cmd in ("run-ble", "ble"):
        if any(h in sys.argv[2:] for h in ("-h", "--help", "help")):
            print("""
Usage:
  ./run_ble.sh [file] [hub_name]
  python robot.py run-ble [file] [--name <hub_name>]

Parameters:
  file      (Optional) Name or path of the Python script to run (e.g. bioGlow_lincoln.py)
  hub_name  (Optional) Bluetooth name of the hub (e.g. "BioGlow")
""")
            sys.exit(0)

        target_file = None
        extra_args = []
        i = 2
        while i < len(sys.argv):
            arg = sys.argv[i]
            if arg in ("--name", "-n") and i + 1 < len(sys.argv):
                extra_args.extend(["--name", sys.argv[i + 1]])
                i += 2
            elif not arg.startswith("-") and target_file is None:
                target_file = arg
                i += 1
            elif not arg.startswith("-") and "--name" not in extra_args and "-n" not in extra_args:
                # 2nd positional parameter is treated as hub name
                extra_args.extend(["--name", arg])
                i += 1
            else:
                extra_args.append(arg)
                i += 1
                
        resolved_file = resolve_target_file(target_file)
        print(f"🚀 Running '{resolved_file.name}' over Bluetooth (BLE)...")
        sys.exit(run_command(base_cmd + ["run", "ble", str(resolved_file)] + extra_args))

    elif cmd in ("run-usb", "usb"):
        if any(h in sys.argv[2:] for h in ("-h", "--help", "help")):
            print("""
Usage:
  ./run_usb.sh [file]
  python robot.py run-usb [file]

Parameters:
  file      (Optional) Name or path of the Python script to run
""")
            sys.exit(0)

        target_file = None
        extra_args = []
        i = 2
        while i < len(sys.argv):
            arg = sys.argv[i]
            if not arg.startswith("-") and target_file is None:
                target_file = arg
                i += 1
            else:
                extra_args.append(arg)
                i += 1
                
        resolved_file = resolve_target_file(target_file)
        print(f"🔌 Running '{resolved_file.name}' over USB...")
        sys.exit(run_command(base_cmd + ["run", "usb", str(resolved_file)] + extra_args))

    elif cmd in ("compile", "check"):
        if any(h in sys.argv[2:] for h in ("-h", "--help", "help")):
            print("""
Usage:
  ./compile.sh [file]
  python robot.py compile [file]

Parameters:
  file      (Optional) Name or path of the Python script to compile
""")
            sys.exit(0)

        target_file = sys.argv[2] if len(sys.argv) > 2 else None
        resolved_file = resolve_target_file(target_file)
        print(f"🔍 Compiling '{resolved_file.name}' to check for syntax errors...")
        ret = run_command(base_cmd + ["compile", str(resolved_file)])
        if ret == 0:
            print(f"✅ Compilation successful! '{resolved_file.name}' has valid Pybricks syntax.")
        sys.exit(ret)

    elif cmd in ("devices", "scan"):
        sys.exit(scan_bluetooth_devices())

    else:
        # Check if first argument is actually a python file: e.g. python robot.py bioGlow_lincoln.py
        p = Path(cmd)
        if p.exists() or (WORKSPACE_DIR / p).exists() or (WORKSPACE_DIR / f"{p}.py").exists():
            resolved_file = resolve_target_file(cmd)
            print(f"🚀 Running '{resolved_file.name}' over Bluetooth (BLE)...")
            sys.exit(run_command(base_cmd + ["run", "ble", str(resolved_file)] + sys.argv[2:]))
        else:
            print(f"Unknown command: '{cmd}'. Run 'python robot.py --help' for usage.")
            sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Disconnected from hub.")
        sys.exit(0)
