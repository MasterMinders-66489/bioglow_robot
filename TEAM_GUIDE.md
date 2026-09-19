# 🤖 BioGlow Robot – FLL Team Guide & Setup

Welcome to the **BioGlow** First LEGO League (FLL) robotics codebase! This guide covers everything you need to get your computer set up, download the code, connect to the Spike Prime robot, and safely collaborate using Git and the Antigravity IDE.

---

## 👥 Team Run Assignments

Each team member is responsible for **one dedicated mission file**. You will only edit your assigned file:

| Team Member | Run File | Mission / Purpose |
| :--- | :--- | :--- |
| **Alekhya** | `run_Alekhya.py` | Shipwreck & Crane mission |
| **Lincoln** | `run_Lincoln.py` | Brush, Topsoil & Minecart missions |
| **Omar** | `run_Omar.py` | Forge & Millstone missions |
| **Eric** | `run_Eric.py` | Basket & Ring missions |
| **Bryan** | `run_Bryan.py` | Run 5 missions |
| **Liam** | `run_Liam.py` | Run 6 missions |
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

1. Turn on the Spike Prime Hub (press the Center button).
2. Ensure Bluetooth is enabled on your computer.
3. Open `main.py` in Antigravity IDE.
4. Click the **Pybricks / Bluetooth** icon in the sidebar or bottom status bar to pair with the Spike Prime hub.
5. Click **Download and Run** (or the Play button).
6. **Using the Robot Menu:**
   * **Left / Right Buttons**: Cycle through numbers (`1` to `6`) and the battery indicator.
   * **Center Button**: Launch the selected run!
   * **Bluetooth Button**: Emergency Stop button.

---

## 🌿 Step 3: Git Workflow (How to Work Daily)

```mermaid
flowchart TD
    A["1. Pull latest 'main' branch"] --> B["2. Switch to your personal branch (e.g., 'run-alekhya')"]
    B --> C["3. Edit ONLY your run file & test on the mat"]
    C --> D["4. Commit & Push your changes to GitHub"]
    D --> E["5. When mission is perfected: Create Pull Request to merge into 'main'"]
```

### 1. Create Your Personal Branch (Do this first time)
Never work directly on `main`. Create your own branch named after your run and name:
* In the bottom-left status bar of Antigravity, click on `main` (or open the Source Control tab on the left `Ctrl+Shift+G`).
* Click **Create new branch...**
* Name it:
  * Alekhya: `run-alekhya`
  * Lincoln: `run-lincoln`
  * Omar: `run-omar`
  * Eric: `run-eric`
  * Bryan: `run-bryan`
  * Liam: `run-liam`

### 2. Daily Practice Routine
1. **Get latest changes from teammates:**
   ```bash
   git checkout main
   git pull origin main
   git checkout <your-branch>
   git merge main
   ```
   *(Or in Antigravity's Source Control panel, click `...` ➔ **Pull**).*

2. **Edit your code:**
   * Open your file (e.g., `run_Alekhya.py`).
   * Write your mission movements, motor speeds, and wait commands.
   * Test on the practice mat.

3. **Save and Upload (Commit & Push):**
   * Open the **Source Control** tab on the left (`Ctrl+Shift+G`).
   * You will see your changed file under **Changes**.
   * Type a short message describing what you did (e.g., *"Fixed turn angle for crane mission"*).
   * Click the checkmark **Commit** button.
   * Click **Sync Changes** (or **Push**).

4. **When your run is 100% finished and tested:**
   * Go to https://github.com/rfguys-design/bioglow_robot.
   * Click **Compare & pull request**.
   * Ask the coach or team lead to review and merge it into `main`!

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
