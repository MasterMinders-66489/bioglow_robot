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
def _init_win32_ble() -> None:
    """Initializes WinRT MTA apartment on Windows for Bleak Bluetooth support."""
    if sys.platform == "win32":
        try:
            from bleak_winrt._winrt import MTA, init_apartment
            init_apartment(MTA)
        except ImportError:
            try:
                from winrt._winrt import MTA, init_apartment
                init_apartment(MTA)
            except ImportError:
                pass


def run_with_live_reload(conntype: str, target_file: Path, hub_name: str | None = None) -> int:
    """
    Connects to the Pybricks hub (BLE or USB), uploads and starts target_file,
    and watches target_file for changes on disk to automatically stop, recompile,
    upload, and restart the program without disconnecting.
    """
    # If invoked outside .venv, re-exec inside .venv so pybricksdev is available
    try:
        import pybricksdev  # noqa: F401
    except ImportError:
        win_py = WORKSPACE_DIR / ".venv" / "Scripts" / "python.exe"
        unix_py = WORKSPACE_DIR / ".venv" / "bin" / "python"
        venv_py = win_py if win_py.exists() else (unix_py if unix_py.exists() else None)
        if venv_py and Path(sys.executable).resolve() != venv_py.resolve():
            return subprocess.call([str(venv_py), str( Path(__file__).resolve() )] + sys.argv[1:])
        print("❌ Error: pybricksdev is not installed in the current Python environment.")
        print("Run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt")
        return 1

    _init_win32_ble()

    import asyncio
    import threading
    from pybricksdev.compile import compile_multi_file
    from pybricksdev.connections.pybricks import (
        ConnectionState,
        HubCapabilityFlag,
        StatusFlag,
    )

    async def _connect_hub():
        if conntype == "ble":
            from pybricksdev.ble import find_device as find_ble
            from pybricksdev.connections.pybricks import PybricksHubBLE

            print(f"📡 Searching for {hub_name or 'any hub with Pybricks service'}...")
            device_or_address = await find_ble(hub_name)
            hub = PybricksHubBLE(device_or_address)
        elif conntype == "usb":
            from usb.core import find as find_usb
            from pybricksdev.connections.pybricks import PybricksHubUSB
            from pybricksdev.usb import (
                EV3_USB_PID,
                LEGO_USB_VID,
                MINDSTORMS_INVENTOR_USB_PID,
                NXT_USB_PID,
                SPIKE_ESSENTIAL_USB_PID,
                SPIKE_PRIME_USB_PID,
            )

            def is_pybricks_usb(dev):
                return (
                    dev.idVendor == LEGO_USB_VID
                    and dev.idProduct
                    in [
                        NXT_USB_PID,
                        EV3_USB_PID,
                        SPIKE_PRIME_USB_PID,
                        SPIKE_ESSENTIAL_USB_PID,
                        MINDSTORMS_INVENTOR_USB_PID,
                    ]
                    and dev.product.endswith("Pybricks")
                )

            device_or_address = find_usb(custom_match=is_pybricks_usb)
            if device_or_address is None:
                print("❌ Pybricks Hub not found over USB.", file=sys.stderr)
                sys.exit(1)
            hub = PybricksHubUSB(device_or_address)
        else:
            raise ValueError(f"Unknown connection type: {conntype}")

        await hub.connect()
        hub.print_output = True
        hub._enable_line_handler = True
        hub.script_dir = str(target_file.parent)
        return hub

    async def _upload_and_start(hub, is_reload: bool = False) -> bool:
        abi = (
            (6, 1)
            if (hub._capability_flags & HubCapabilityFlag.USER_PROG_MULTI_FILE_MPY6_1_NATIVE)
            else (hub._mpy_abi_version or 6)
        )
        try:
            mpy = await compile_multi_file(str(target_file), abi)
        except Exception:
            print(f"\n❌ Compilation error in '{target_file.name}' — fix and save again to reload.")
            return False

        if is_reload:
            print(f"\n🔄 Detected save — reloading '{target_file.name}' on hub...")

        if bool(hub.status_observable.value & StatusFlag.USER_PROGRAM_RUNNING):
            try:
                await hub.stop_user_program()
                for _ in range(40):
                    if not bool(hub.status_observable.value & StatusFlag.USER_PROGRAM_RUNNING):
                        break
                    await asyncio.sleep(0.05)
                await asyncio.sleep(0.15)
            except Exception as e:
                print(f"⚠️ Could not stop running program cleanly: {e}")

        hub.log_file = None
        hub.output = []
        hub._stdout_buf.clear()
        hub.print_output = True
        hub._enable_line_handler = True
        hub.script_dir = str(target_file.parent)

        if hub._mpy_abi_version:
            await hub.run(str(target_file), wait=False)
        else:
            await hub.download_user_program(mpy)
            await hub.start_user_program()

        print(f"✅ Running '{target_file.name}' on hub!")
        print(
            f"👀 Live Reload active: Save '{target_file.name}' (Cmd+S / Ctrl+S) to auto-upload, "
            "press Enter to restart, or Ctrl+C to disconnect.\n"
        )
        return True

    async def _runner():
        hub = await _connect_hub()
        manual_reload_event = asyncio.Event()
        loop = asyncio.get_running_loop()

        if sys.stdin.isatty():
            def _stdin_listener():
                while True:
                    line = sys.stdin.readline()
                    if not line:
                        break
                    loop.call_soon_threadsafe(manual_reload_event.set)

            t = threading.Thread(target=_stdin_listener, daemon=True)
            t.start()

        try:
            await _upload_and_start(hub, is_reload=False)
            last_mtime_ns = target_file.stat().st_mtime_ns if target_file.exists() else 0
            last_bytes = target_file.read_bytes() if target_file.exists() else b""

            while True:
                await asyncio.sleep(0.25)

                if hub.connection_state_observable.value == ConnectionState.DISCONNECTED:
                    print("\n⚠️ Hub disconnected. Waiting 2s to reconnect (or press Ctrl+C to exit)...")
                    await asyncio.sleep(2.0)
                    try:
                        hub = await _connect_hub()
                        await _upload_and_start(hub, is_reload=False)
                    except Exception:
                        continue

                if manual_reload_event.is_set():
                    manual_reload_event.clear()
                    if target_file.exists():
                        last_mtime_ns = target_file.stat().st_mtime_ns
                        last_bytes = target_file.read_bytes()
                    await _upload_and_start(hub, is_reload=True)
                    continue

                if target_file.exists():
                    try:
                        current_mtime_ns = target_file.stat().st_mtime_ns
                    except OSError:
                        continue

                    if current_mtime_ns != last_mtime_ns:
                        # Short debounce so atomic editor saves complete
                        await asyncio.sleep(0.15)
                        try:
                            last_mtime_ns = target_file.stat().st_mtime_ns
                            current_bytes = target_file.read_bytes()
                        except OSError:
                            continue

                        if current_bytes != last_bytes:
                            last_bytes = current_bytes
                            await _upload_and_start(hub, is_reload=True)
        finally:
            try:
                if hub.connection_state_observable.value == ConnectionState.CONNECTED:
                    await hub.disconnect()
            except Exception:
                pass

    try:
        asyncio.run(_runner())
        return 0
    except KeyboardInterrupt:
        print("\n⏹️ Disconnected from hub.")
        return 0


def scan_bluetooth_devices():
    """Scans for nearby Pybricks hubs via Bluetooth Low Energy."""
    _init_win32_ble()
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
  python robot.py run-ble [file] [--name <hub_name>] [--no-watch] [--no-wait]

Parameters:
  file        (Optional) Name or path of the Python script to run (e.g. bioGlow_lincoln.py)
  hub_name    (Optional) Bluetooth name of the hub (e.g. "BioGlow")
  --no-watch  Disable automatic live reload on file save
  --no-wait   Upload, start, and immediately disconnect
""")
            sys.exit(0)

        target_file = None
        hub_name = None
        extra_args = []
        use_live_reload = True
        i = 2
        while i < len(sys.argv):
            arg = sys.argv[i]
            if arg in ("--name", "-n") and i + 1 < len(sys.argv):
                hub_name = sys.argv[i + 1]
                extra_args.extend(["--name", hub_name])
                i += 2
            elif arg == "--no-watch":
                use_live_reload = False
                i += 1
            elif arg == "--watch":
                use_live_reload = True
                i += 1
            elif arg in ("--no-wait", "--no-start", "--stay-connected"):
                use_live_reload = False
                extra_args.append(arg)
                i += 1
            elif not arg.startswith("-") and target_file is None:
                target_file = arg
                i += 1
            elif not arg.startswith("-") and hub_name is None:
                # 2nd positional parameter is treated as hub name
                hub_name = arg
                extra_args.extend(["--name", arg])
                i += 1
            else:
                extra_args.append(arg)
                i += 1
                
        resolved_file = resolve_target_file(target_file)
        print(f"🚀 Running '{resolved_file.name}' over Bluetooth (BLE)...")
        if use_live_reload:
            sys.exit(run_with_live_reload("ble", resolved_file, hub_name))
        sys.exit(run_command(base_cmd + ["run", "ble", str(resolved_file)] + extra_args))

    elif cmd in ("run-usb", "usb"):
        if any(h in sys.argv[2:] for h in ("-h", "--help", "help")):
            print("""
Usage:
  ./run_usb.sh [file]
  python robot.py run-usb [file] [--no-watch] [--no-wait]

Parameters:
  file        (Optional) Name or path of the Python script to run
  --no-watch  Disable automatic live reload on file save
  --no-wait   Upload, start, and immediately disconnect
""")
            sys.exit(0)

        target_file = None
        extra_args = []
        use_live_reload = True
        i = 2
        while i < len(sys.argv):
            arg = sys.argv[i]
            if arg == "--no-watch":
                use_live_reload = False
                i += 1
            elif arg == "--watch":
                use_live_reload = True
                i += 1
            elif arg in ("--no-wait", "--no-start", "--stay-connected"):
                use_live_reload = False
                extra_args.append(arg)
                i += 1
            elif not arg.startswith("-") and target_file is None:
                target_file = arg
                i += 1
            else:
                extra_args.append(arg)
                i += 1
                
        resolved_file = resolve_target_file(target_file)
        print(f"🔌 Running '{resolved_file.name}' over USB...")
        if use_live_reload:
            sys.exit(run_with_live_reload("usb", resolved_file))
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
            hub_name = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else None
            print(f"🚀 Running '{resolved_file.name}' over Bluetooth (BLE)...")
            sys.exit(run_with_live_reload("ble", resolved_file, hub_name))
        else:
            print(f"Unknown command: '{cmd}'. Run 'python robot.py --help' for usage.")
            sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Disconnected from hub.")
        sys.exit(0)
