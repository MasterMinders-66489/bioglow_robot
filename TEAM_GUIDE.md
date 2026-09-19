# 🤖 BioGlow Robot – FLL Team Guide & Setup

Welcome to the **BioGlow** First LEGO League (FLL) robotics codebase! This guide covers everything you need to get your computer set up, download the code, connect to the Spike Prime robot, and safely collaborate using Git and the Antigravity IDE.

---

## 👥 Team Run Assignments

Each team member is responsible for **one dedicated mission file**. You will only edit your assigned file:

| Team Member | Run File | Assigned Missions |
| :--- | :--- | :--- |
| **Omar** | `run_Omar.py` | **Mission 01:** Drone Survey & **Mission 02:** Exploding Seeds |
| **Alekhya** | `run_Alekhya.py` | **Mission 04:** Lucky Leaves & **Mission 05:** Reaching Roots |
| **Bryan** | `run_Bryan.py` | **Mission 06:** Leafcutter Frenzy, **Mission 07:** Humongous Fungus & **Mission 11:** Window to the Past |
| **Lincoln** | `run_Lincoln.py` | **Mission 08:** Tangled & **Mission 09:** Research Platform |
| **Liam** | `run_Liam.py` | **Mission 12:** Forest Elder & **Mission 13:** Keystone Species |
| **Eric** | `run_Eric.py` | **Mission 15:** Biocentric Architecture |
| **Shared** | `cross.py` | Field cross transition (available as needed) |
| **Shared / Coach** | `robot.py` | Robot hardware config & helpers (**Do NOT edit directly**) |
| **Shared / Coach** | `main.py` | Hub 5x5 menu selector & launcher (**Do NOT edit directly**) |

> [!TIP]
> **Flexible Run Order:** Files are named by person (e.g., `run_Alekhya.py`) rather than number. This means our team can easily re-order which run happens 1st, 2nd, or 3rd in `main.py` at any time without needing to rename files!

> [!IMPORTANT]
> **The Golden Rule:** **Only edit your assigned run file!** 
> * Do **not** edit `robot.py` or `main.py`.
> * If you need a new robot motor, sensor, or helper function, discuss it with the team and coach first.

---

## 🛠️ Step 1: Initial Setup (One-time)

### 1. Install Python (Required)
Python is needed so the IDE can give you code autocomplete, check for syntax errors, and run code tools.
1. Download Python from **[python.org/downloads](https://www.python.org/downloads/)** (choose Python 3.10, 3.11, or newer).
2. **⚠️ VERY IMPORTANT (Windows users):** When the installer opens, check the box at the bottom that says **"Add python.exe to PATH"** before clicking Install!
3. To verify it is installed, open your terminal / command prompt and type:
   ```bash
   python --version
   ```

### 2. Accept the GitHub Invite
1. Check your email for an invitation to join **`rfguys-design/bioglow_robot`**.
2. Click **Accept invitation** (or visit https://github.com/rfguys-design/bioglow_robot).

### 3. Clone (Download) the Project to Your Computer
Open a terminal / Git Bash or GitHub Desktop, and run:
```bash
git clone https://github.com/rfguys-design/bioglow_robot.git
```
*(Or in Antigravity IDE: Press `Ctrl+Shift+P`, type `Git: Clone`, paste `https://github.com/rfguys-design/bioglow_robot.git`, and choose a folder).*

### 4. Open the Project in Antigravity IDE
1. Open **Antigravity IDE**.
2. Go to **File** ➔ **Open Folder...**
3. Select the `bioglow_robot` folder.

### 5. Install the Python & Pybricks Extensions
1. In Antigravity IDE, click on the **Extensions** icon on the left sidebar (or press `Ctrl+Shift+X`).
2. Search for **Python** (by Microsoft) and click **Install** (gives you syntax highlighting and error checking).
3. Search for **Pybricks** and click **Install** (lets you connect and download to the Spike Prime hub).

---

## 🔌 Step 2: Connecting the Robot & Running Code

1. **Turn on the Spike Prime Hub** (hold the Center button until it beeps and lights up).
2. **Ensure Bluetooth is enabled** on your computer.
3. Look at the bottom blue status bar in Antigravity IDE and click **"Select LEGO robot"**:
   * A dropdown menu will appear at the top of your screen.
   * Choose **SPIKE Prime Hub** (or Bluetooth / Pybricks Hub).
   * In the Bluetooth pairing popup, select your hub and click **Pair / Connect**.
4. Once connected, the status bar will display your robot's name and battery level.
5. Open **`main.py`** in the editor.
6. Click the **Play button (▶)** in the top-right corner of Antigravity to download and run the project!
7. **Using the Robot Hub Menu:**
   * **Left / Right Buttons:** Cycle through run numbers (`1` to `6`) and battery info.
   * **Center Button:** Launches the selected run!
   * **Bluetooth Button:** Emergency Stop (aborts the run immediately).

---

## 🌿 Step 3: Daily Routine – Every Time You Open Antigravity

Follow this exact step-by-step routine every time you sit down to work:

```mermaid
flowchart TD
    A["1. Open Antigravity & Check Branch (e.g., 'run-bryan')"] --> B["2. Click Sync / Pull to get latest changes"]
    B --> C["3. Connect Robot ('Select LEGO robot' in status bar)"]
    C --> D["4. Edit ONLY your run file (e.g., run_Bryan.py)"]
    D --> E["5. Test: Open main.py & click Play ▶"]
    E --> F["6. End of practice: Commit & Push to GitHub"]
```

### ✅ Step-by-Step Daily Checklist:

#### 1. Check Your Branch (Bottom-Left Corner)
* Look at the bottom-left corner of the Antigravity window.
* It should display **your branch name** (e.g., `run-bryan` or `run-alekhya`), **NOT** `main`.
* *If it says `main`:* Click on `main` in the bottom-left bar, and choose your personal branch from the list. (If you haven't created your branch yet, see below).

#### 2. Pull Latest Changes from GitHub (Get Your Teammates' Updates)
Before editing, make sure you have the newest code from the team:
* **Visual Way (Easiest):**
  1. Click the **Source Control** icon on the left sidebar (looks like a branching tree, or press `Ctrl+Shift+G`).
  2. Click the **three dots (`...`)** at the top of the Source Control panel.
  3. Click **Pull**.
* **Terminal Way:**
  ```bash
  git pull origin main
  ```

#### 3. Connect to the Robot
* Turn on your Spike Prime Hub.
* Click **"Select LEGO robot"** in the bottom status bar and connect.

#### 4. Edit ONLY Your Assigned File
* Open your file (e.g. `run_Bryan.py` or `run_Omar.py`).
* Write and adjust your mission movements.
* Remember: **Never edit `robot.py` or `main.py`!**

#### 5. Test on the Robot Mat
* Click on the **`main.py`** tab so it is active in your editor.
* Click the **Play button (▶)** in the top-right corner.
* On the robot hub screen, use the **Right button** to navigate to your run number, then press the **Center button** to launch it!

#### 6. End of Practice: Save & Push to GitHub (Never Lose Your Work!)
When practice is over or your mission improves, upload your progress to GitHub:
1. Open the **Source Control** tab on the left (`Ctrl+Shift+G`).
2. You will see your run file listed under **Changes**.
3. In the "Message" box, type a short note about what you changed (e.g., *"Added second turn and lowered speed to 400"*).
4. Click the blue **Commit** button (or the checkmark icon).
5. Click **Sync Changes** (or **Push**).
*Your work is now safely saved in the cloud on GitHub!*

---

### 🆕 First-Time Only: Creating Your Branch
You only need to do this once on your computer:
1. Open Antigravity IDE with the `bioglow_robot` folder.
2. In the bottom-left status bar, click on **`main`**.
3. Select **"Create new branch..."** from the top menu.
4. Name your branch using lowercase and dashes:
   * Alekhya: `run-alekhya`
   * Lincoln: `run-lincoln`
   * Omar: `run-omar`
   * Eric: `run-eric`
   * Bryan: `run-bryan`
   * Liam: `run-liam`
5. Press `Enter`. You are now working safely on your own branch!

---

## 💡 Pybricks Code Cheat Sheet

All your files already import the hardware helpers from `robot.py`. Here are the most common commands:

### Driving Movements
```python
# Drive forward 200 mm (use negative numbers to back up)
drivebase.straight(200)

# Turn to an absolute compass angle (e.g. 0 = north, 90 = east, -90 = west)
turnto(90)

# Curve drive: radius in mm, angle in degrees
drivebase.curve(150, 90)

# Change driving speed & acceleration
drivebase.settings(straight_speed=600, straight_acceleration=500, turn_rate=300, turn_acceleration=250)
```

### Motor Attachments
```python
# Move left attachment motor: speed, target angle in degrees
motorattachmentleft.run_target(600, -200)

# Move right attachment motor without waiting (runs in background)
motorattachmentright.run_target(1110, 500, wait=False)
```

### Timing & Sensors
```python
# Pause execution for 500 milliseconds (0.5 seconds)
wait(500)

# Reset heading/gyro at the start of your run
initrun(0)  # Facing North
```

---

## 🤖 Asking Antigravity AI for Help

Since you are using **Antigravity IDE**, you have an AI assistant built right into your editor! You can ask questions anytime by opening the Antigravity chat:

* *"How do I make motorattachmentleft move while the drivebase is turning?"*
* *"Explain how turnto(-45) works in my run file."*
* *"Why did git say I have uncommitted changes?"*
* *"Help me tune the drivebase straight_speed for my run."*

Happy building and good luck this season! 🚀🏆
