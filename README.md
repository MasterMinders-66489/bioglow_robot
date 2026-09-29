# BioGlow Robot - LEGO SPIKE Prime & Pybricks

Robotics codebase for LEGO SPIKE Prime running [Pybricks](https://pybricks.com/).

---

## 🛠️ One-Time Setup

Ensure Python 3.10+ is installed on your computer.

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows (Command Prompt / PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🚀 Running Your Robot Scripts

Scripts can be run with parameter arguments (e.g. passing your own filename, or passing your robot's Bluetooth hub name). If no file is specified, the script presents an interactive menu listing available robot scripts.

### 1. Run over Bluetooth (BLE)
Turn on your SPIKE Prime hub (blinking blue light).

- **macOS / Linux:**
  ```bash
  ./run_ble.sh bioGlow_lincoln.py
  # With a specific hub name:
  ./run_ble.sh bioGlow_lincoln.py "BioGlow"
  # Interactive mode:
  ./run_ble.sh
  ```

- **Windows (Command Prompt / Batch):**
  ```cmd
  run_ble.bat bioGlow_lincoln.py
  run_ble.bat bioGlow_lincoln.py "BioGlow"
  run_ble.bat
  ```

- **Windows (PowerShell):**
  ```powershell
  .\run_ble.ps1 bioGlow_lincoln.py
  .\run_ble.ps1 bioGlow_lincoln.py "BioGlow"
  .\run_ble.ps1
  ```

---

### 2. Run over USB Cable
Connect the SPIKE Prime hub to your computer via USB-C cable.

- **macOS / Linux:**
  ```bash
  ./run_usb.sh bioGlow_lincoln.py
  ```

- **Windows:**
  ```cmd
  run_usb.bat bioGlow_lincoln.py
  ```
  *(or `.\run_usb.ps1 bioGlow_lincoln.py` in PowerShell)*

---

### 3. Check Syntax Offline (Compile)
Validates and compiles your script to MicroPython bytecode without connecting to the robot:

- **macOS / Linux:**
  ```bash
  ./compile.sh bioGlow_lincoln.py
  ```

- **Windows:**
  ```cmd
  compile.bat bioGlow_lincoln.py
  ```
  *(or `.\compile.ps1 bioGlow_lincoln.py` in PowerShell)*

---

### 4. Cross-Platform Unified Python Runner (`robot.py`)
You can also use `robot.py` directly on any OS:

```bash
# Compile / check syntax
python robot.py compile bioGlow_lincoln.py

# Run over BLE
python robot.py run-ble bioGlow_lincoln.py
python robot.py run-ble bioGlow_lincoln.py --name "BioGlow"

# Run over USB
python robot.py run-usb bioGlow_lincoln.py

# Scan for nearby Bluetooth hubs
python robot.py devices
```

---

## 💻 VS Code & Antigravity IDE Integration

- **F5 / Run & Debug**: Open any robot script and press **F5** (or click *Run and Debug*) to execute directly on the hub.
- **Tasks**: Press `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows) -> **Tasks: Run Task** -> select compile or run tasks.
