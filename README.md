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
> **Why does the script stay connected by default?**
> By default, `pybricksdev` stays attached to your hub to stream real-time sensor data and `print(...)` statements to your terminal while your code runs. Because mission selector scripts use an infinite `while True:` loop, the program stays active on the robot until you stop it.
>
> - **To run standalone and exit immediately**: Add `--no-wait`.
> - **To disconnect manually**: Press `Ctrl+C` in your terminal anytime.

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
