# BioGlow Robot - LEGO SPIKE Prime & Pybricks

Robotics codebase for LEGO SPIKE Prime running [Pybricks MicroPython firmware](https://pybricks.com/).

---

## 🛠️ One-Time Setup

Ensure **Python 3.10+** is installed on your computer.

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

## 🔍 Step 1: Discover Your Hub (Bluetooth Scan)

Before uploading code over Bluetooth, make sure your SPIKE Prime hub is detected and check its Bluetooth name.

1. **Turn on the Hub**: Press the center button once. The status light will pulse/blink blue.
2. **Scan for devices**:

   ```bash
   python robot.py devices
   ```

   *(or `python robot.py scan`)*

**Sample Output:**

```text
📡 Scanning for Bluetooth devices (8s)...

✅ Found 1 Pybricks Hub(s):
   • DCR-24 (Signal: -45 dBm, Address: FEDD38C8-BC0C-CD15-7792-2B22251569F2)

To run your program on this hub:
   ./run_ble.sh bioglow_bryan.py "DCR-24"
```

---

## 🚀 Step 2: Upload & Run Code on the Robot

### Option A: Upload over Bluetooth (BLE)

Turn on your SPIKE Prime hub (blinking/pulsing blue light).

- **macOS / Linux:**

  ```bash
  # Run directly with your script:
  ./run_ble.sh bioglow_bryan.py

  # Target a specific hub name:
  ./run_ble.sh bioglow_bryan.py "DCR-24"

  # Upload and exit immediately (run standalone on table):
  ./run_ble.sh bioglow_bryan.py "DCR-24" --no-wait

  # Interactive mode (select from menu):
  ./run_ble.sh
  ```

- **Windows (Command Prompt / Batch):**

  ```cmd
  run_ble.bat bioglow_bryan.py "DCR-24"
  run_ble.bat bioglow_bryan.py "DCR-24" --no-wait
  run_ble.bat
  ```

- **Windows (PowerShell):**

  ```powershell
  .\run_ble.ps1 bioglow_bryan.py "DCR-24"
  .\run_ble.ps1 bioglow_bryan.py "DCR-24" --no-wait
  .\run_ble.ps1
  ```

> [!NOTE]
> **Live Reload is Active by Default!**
> When you connect via `run_ble` or `run_usb`, the runner stays attached to your hub to stream real-time `print(...)` logs **and watches your Python script for changes**:
> - **Auto-Upload on Save**: Every time you save (`Cmd+S` / `Ctrl+S`) in your editor, the runner automatically compiles the updated file, stops the current program on the hub remotely, uploads the new bytecode over the existing connection, and starts it—no need to touch the hub or reconnect Bluetooth.
> - **Manual Restart**: Press **`Enter`** in the terminal at any time to re-upload and restart the script on the hub.
> - **Disable Live Reload**: Pass `--no-watch` if you do not want file saves to auto-reload.
> - **Run Standalone & Exit Immediately**: Add `--no-wait`.
> - **Disconnect Manually**: Press `Ctrl+C` in your terminal anytime.

---

### Option B: Upload over USB-C Cable

If Bluetooth is congested or you want a wired connection:

1. Connect the SPIKE Prime hub to your computer via USB-C cable.
2. Turn on the hub.
3. Run:

- **macOS / Linux:**

  ```bash
  ./run_usb.sh bioglow_bryan.py
  ```

- **Windows:**

  ```cmd
  run_usb.bat bioglow_bryan.py
  ```

  *(or `.\run_usb.ps1 bioglow_bryan.py` in PowerShell)*

---

## 🔍 Step 3: Offline Syntax Check (Compile)

Validate and compile your MicroPython script into bytecode without connecting to the physical robot. This catches syntax errors instantly:

- **macOS / Linux:**

  ```bash
  ./compile.sh bioglow_bryan.py
  ```

- **Windows:**

  ```cmd
  compile.bat bioglow_bryan.py
  ```

  *(or `.\compile.ps1 bioglow_bryan.py` in PowerShell)*

---

## 📊 Instrumenting & Reading Device Data in Terminal

Pybricks automatically streams all standard Python `print(...)` statements over Bluetooth (BLE) or USB directly into your terminal in real time. You can instrument any script to monitor sensor feedback, diagnose motor positions, and tune FLL missions.

### 1. Ready-to-Run Telemetry Dashboard (`telemetry.py`)

A pre-built diagnostic tool [telemetry.py](telemetry.py) is included in the workspace:

```bash
./run_ble.sh telemetry.py "DCR-24"
```

**Live Output in Terminal:**
```text
Heading:   44.8° | Drive: L=  320° R=  318° | Attach: L=  -45° R=   90° | Batt: 8.24V
Heading:   45.1° | Drive: L=  320° R=  318° | Attach: L=  -45° R=   90° | Batt: 8.24V
```

- **Hand-Tuning Targets**: Move the robot or attachments by hand on the mat to read exact degree targets live.
- **Zero-Out Button**: Press the **Center button** on the hub to reset all angles back to `0°`.
- **Disconnect**: Press `Ctrl+C` in your terminal when finished.

---

### 2. Instrumenting Your Own Scripts (`bioglow_bryan.py`)

Add `print(...)` calls at key milestones in your code to inspect hardware values during a run:

#### 🧭 Gyro / IMU
```python
# Current heading (yaw angle in degrees):
heading = hub.imu.heading()
print(f"Heading: {heading}°")

# Pitch and roll tilt:
pitch, roll = hub.imu.tilt()
print(f"Pitch: {pitch}°, Roll: {roll}°")

# Reset heading to 0° (e.g. after squaring up against a wall):
hub.imu.reset_heading(0)
```

#### ⚙️ Motor Position, Speed & Load
```python
# Current position of a motor in degrees:
left_pos = motordriveleft.angle()
attachment_pos = motorattachmentleft.angle()
print(f"Drive Left: {left_pos}°, Attachment: {attachment_pos}°")

# Motor rotational speed (deg/s):
speed = motordriveleft.speed()

# Motor load / resistance torque (useful for stall detection):
load = motorattachmentleft.load()
print(f"Attachment motor load: {load} mNm")

# Reset motor angle counter to 0:
motorattachmentleft.reset_angle(0)
```

#### 📏 DriveBase Tracking
```python
# Distance driven since last reset (in mm):
dist = drivebase.distance()
angle = drivebase.angle()
print(f"Driven: {dist} mm | Angle: {angle}°")

# Reset drivebase distance and angle counters:
drivebase.reset()
```

#### 🎨 Color & Distance Sensors (if equipped)
```python
# Surface reflection percentage (0 - 100%):
reflection = colorsensor.reflection()
print(f"Floor Reflection: {reflection}%")

# Detected color:
detected_color = colorsensor.color()
print(f"Detected Color: {detected_color}")

# Distance to obstacle (mm):
distance_mm = ultrasonicsensor.distance()
print(f"Obstacle Distance: {distance_mm} mm")
```

#### 🔋 Battery & Power
```python
# Battery voltage (V) and current draw (mA):
voltage_v = hub.battery.voltage() / 1000.0
current_ma = hub.battery.current()
print(f"Battery: {voltage_v:.2f}V, Current: {current_ma}mA")
```

---

### 3. Practical Instrumentation Patterns

#### Pattern A: Logging Mission Step Progress
```python
def run1():
    initrun(0)
    print(f"▶️ [Run 1] Started at heading {hub.imu.heading()}°")
    
    drivebase.straight(300)
    print(f"  ✓ Reached target 1: Dist={drivebase.distance()}mm, Heading={hub.imu.heading()}°")
    
    motorattachmentleft.run_target(500, 180)
    print(f"  ✓ Attachment deployed to {motorattachmentleft.angle()}°")
```

#### Pattern B: Hand-Tuning Attachment Angles
To find the exact target angle for an attachment mechanism without guessing:
```python
print("Rotate the attachment by hand to the desired position...")
while True:
    print(f"Attachment Angle: {motorattachmentleft.angle()}°", end="\r")
    wait(100)
```

> [!TIP]
> **Viewing Live Logs**: Run your script **without** `--no-wait` (e.g. `./run_ble.sh bioglow_bryan.py "DCR-24"`). Your terminal will stay connected and display all instrumented output in real time. Press `Ctrl+C` when you want to detach.

---

## 🤖 Unified Python CLI Runner (`robot.py`)

All platform shell scripts wrap around [robot.py](robot.py). You can also run it directly:

```bash
# 1. Scan for nearby Pybricks hubs
python robot.py devices

# 2. Check syntax / compile to bytecode
python robot.py compile bioglow_bryan.py

# 3. Upload & execute over Bluetooth
python robot.py run-ble bioglow_bryan.py
python robot.py run-ble bioglow_bryan.py --name "DCR-24"

# 4. Upload & execute over USB
python robot.py run-usb bioglow_bryan.py

# 5. Interactive picker (omitting filename)
python robot.py run-ble
```

---

## 💡 Hub Status Lights & Troubleshooting

| Hub LED Light | State | Action |
| :--- | :--- | :--- |
| **Pulsing Blue** | Hub is on, advertising BLE, ready for upload | Good to run `./run_ble.sh` |
| **Solid Green / Blue** | Connected to a computer or currently executing | Press center button once to stop running script |
| **Blinking Orange / Red** | Low battery | Plug into charger / USB |
| **Off** | Powered off | Press center button once to turn on |

> [!TIP]
> **One Connection at a Time**: Bluetooth Low Energy only permits a single connection at a time. If you have [code.pybricks.com](https://code.pybricks.com) or the official LEGO app open, close or disconnect it before uploading via CLI.

---

## 🌐 Alternative: Pybricks Web IDE (In-Browser)

You can also program and run code directly in your browser with zero installation:

1. Open Google Chrome or Microsoft Edge.
2. Navigate to **[code.pybricks.com](https://code.pybricks.com)**.
3. Turn on the hub and click the **Bluetooth icon** (top-left) to pair.
4. Copy/paste or open your robot script and click **Play**.
