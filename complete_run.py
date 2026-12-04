from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, Matrix, StopWatch

hub = PrimeHub()
hub.system.set_stop_button((Button.BLUETOOTH))

# Robot configuration
motorattachmentleft = Motor(Port.C)
motorattachmentright = Motor(Port.D)
motorattachmentleft.control.limits(1110, 20000, 200) # speed, acceleration, torque
motorattachmentright.control.limits(1110, 20000, 200)

motordriveleft = Motor(Port.A, Direction.COUNTERCLOCKWISE)
motordriveright = Motor(Port.B)
drivebase = DriveBase(motordriveleft, motordriveright, wheel_diameter = 56, axle_track = 80)
drivebase.use_gyro(True)
print(drivebase.settings(), drivebase.heading_control.pid())
drivebase.settings(600, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
drivebase.heading_control.pid(21000, 2000, 1000, 2, 7) # kp, ki, kd, integral_deadzone, integral_rate

# Wait for IMU to calibrate
hub.light.on(Color.RED)
while not hub.imu.ready(): pass
hub.light.on(Color.MAGENTA)

# ================================ Helper functions ================================

def stopmotors() -> None:
    """Stops all motors to coast.

    """

    motorattachmentleft.stop()
    motorattachmentright.stop()
    drivebase.stop()

def turnto(angle: Number, radius: Number = 0, then: Stop = Stop.HOLD) -> None:
    """Turns to the specified absolute angle.

    Arguments:
        angle (Number, deg): The target angle
        radius (Number, mm): The radius of the curve
        then (Stop): What to do after finishing the movement

    """

    angletoturn: Number = angle - hub.imu.heading()
    if radius == 0: drivebase.turn(angletoturn, then = then)
    else: drivebase.curve(radius, -angletoturn if radius < 0 else angletoturn, then = then)

def initrun(angle: Number) -> None:
    """Starts the run by ramming backward into the wall.

    Arguments:
        angle (Number, deg): The angle the robot is initially facing

    """

    hub.system.set_stop_button((Button.CENTER))

    # Drive backwards a bit, unregulated
    motordriveleft.dc(-50)
    motordriveright.dc(-50)
    wait(300)
    drivebase.brake()

    # Reset angles
    motordriveleft.reset_angle(0)
    motordriveright.reset_angle(0)
    drivebase.reset()
    hub.imu.reset_heading(angle)
    motorattachmentleft.reset_angle(0)
    motorattachmentright.reset_angle(0)

def initrun6(angle: Number) -> None:
    """Resets run sensors and heading without backing into the wall."""
    hub.system.set_stop_button((Button.CENTER))

    motordriveleft.reset_angle(0)
    motordriveright.reset_angle(0)
    drivebase.reset()
    hub.imu.reset_heading(angle)
    motorattachmentleft.reset_angle(0)
    motorattachmentright.reset_angle(0)

def initrun7(angle: Number) -> None:
    """Resets run sensors and treats the left attachment's current position as 300 degrees."""
    hub.system.set_stop_button((Button.CENTER))

    motordriveleft.reset_angle(0)
    motordriveright.reset_angle(0)
    drivebase.reset()
    hub.imu.reset_heading(angle)
    motorattachmentleft.reset_angle(300)
    motorattachmentright.reset_angle(0)

def catcherr(err: BaseException) -> bool:
    stopmotors()

    print(repr(err))

    if isinstance(err, SystemExit) and not any(hub.buttons.pressed()):
        # If a SystemExit is triggered but no button was pressed on the hub,
        # it means you clicked the abort button in the IDE

        hub.speaker.beep(50, 50)
        return True

    hub.light.on(Color.RED)
    hub.speaker.beep(100, 50)
    return False

def batterypercent() -> Number:
    v = hub.battery.voltage() / 1000.0
    c = -59 * v ** 2 + 1015.9 * v - 4271
    return round(c)

def batteryinfo() -> None:
    hub.system.set_stop_button((Button.CENTER))
    hub.display.text("%{}".format(batterypercent()))

# ================================ Run code ================================
def run1() -> None:
   global runindex

   initrun(0) # initialize facing east

   wait(1200)
   motordriveleft.dc(35)
   motordriveright.dc(35)
   motorattachmentright.run_target(600, -25)
   drivebase.straight(314)
   turnto(-44.5)
   drivebase.straight(130)
   motorattachmentright.run_target(1000, 800)
   drivebase.straight(-110)
   turnto(-4)
   drivebase.straight(322)
   motorattachmentright.run_target(1500, 20)
   drivebase.straight(10)
   turnto(-75)
   drivebase.straight(340)
   turnto(46.5)
   saved = drivebase.settings()           # (straight_speed, straight_accel, turn_rate, turn_accel)
   drivebase.settings(straight_speed=232) # mm/s, pick what you want
   drivebase.straight(600)
   drivebase.settings(*saved)             # back to normal
   drivebase.straight(-110)
   turnto(90)
   drivebase.straight(220)
   turnto(160)
   drivebase.straight(800)
#end of Bryan's run 

   runindex +=1

#________Alekhya's Missions flip the rock & Lucky Leaves. (run 8)___________________________
def run2() -> None:
    global runindex

    initrun(0)
    hub.system.set_stop_button((Button.CENTER))
    motordriveleft.dc(35)
    motordriveright.dc(35)

    # <<<< Your code for run 6 goes here <<<<
    drivebase.straight(550)
    drivebase.straight(-550)
    # turnto(30)
    # drivebase.straight(550)
    # turnto(-33)
    # drivebase.straight(380)
    # motorattachmentright.run_target(100,120)
    # drivebase.straight(-440)
    # turnto(33)
    # drivebase.straight(-690)

    runindex += 1


def cross() -> None:
    global runindex
    #drivebase.settings(1000, 1000, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
    initrun(90)
    hub.system.set_stop_button((Button.CENTER))
    drivebase.straight(2000)  # faster speed to cross the field
    #drivebase.settings(600, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
    runindex += 1
    
def run3() -> None: #eric's run
    global runindex

    initrun(0)

    motorattachmentright.run_angle(134679, 200)
    drivebase.straight(455)
    drivebase.turn (-36)
    drivebase.straight(386)
    motorattachmentright.run_angle(5000,-300)
    motorattachmentright.run_angle(200, 550)
    motorattachmentright.run_angle(300, -300)
    drivebase.turn(40)
    motorattachmentright.run_angle(10900, 760)
    drivebase.turn(81)
    drivebase.straight(-90)
    drivebase.turn(88)
    drivebase.straight(-65)
    drivebase.turn(10)
    drivebase.straight(500)
    drivebase.turn(-81)
    drivebase.straight(1000)
  

  

    runindex += 1



#________Omar's Mission 2 exploring seeds. (run 6)___________________________
def run4() -> None: 
    global runindex

    initrun6(0)
    hub.system.set_stop_button((Button.CENTER))
    #motorattachmentright.run_target(1110, 500) #1110 is max speed 500 is up direction, starts from 0
    drivebase.straight(375)
    # for _ in range(2): # number of bang bang - 1
    #     motorattachmentright.run_target(1110, 0) # 0 is down 
    #     motorattachmentright.run_target(1110, 500) # 500 is up
    # motorattachmentright.run_target(1110, 0) # bang down again before turning
    turnto(-55) # going to west 90
    #motorattachmentright.run_target(1110, 500) # take it up to hit the basket
    drivebase.straight(135)
    motorattachmentleft.run_target(1100, 130)
    drivebase.straight(-20)
    motorattachmentleft.run_target(1100, 185, wait=False)
    drivebase.straight(-80)
    #motorattachmentleft.run_target(800, 170)
    #motorattachmentleft.run_target(800, 130)
    #drivebase.straight(-30)
    drivebase.straight(-126)
    turnto(10)
    drivebase.straight(-326)
    motorattachmentleft.run_target(800, 300)
    # turnto(-10) # adjust position to face the hook
    # motorattachmentleft.run_target(1110, 720) # drop down left fork to grab the ring
    # drivebase.straight(-30) # drive back with the ring
    # turnto(-80) # go home
    # drivebase.straight(-600)
    #motorattachmentleft.run_target(800, 550)
    motorattachmentleft.run_target(800, 550)
    runindex += 1

#_______________Omar's Mission 1 Drone Survey (run 7)____________________________________
def run5() -> None: #run7 Mission #1 Drone Survey Omar's run
    global runindex

    initrun6(0)
    drivebase.straight(520)
    turnto(-11)
    drivebase.straight(360)
    turnto(-60)
    #drivebase.straight(50)
   # turnto(-50)
   # drivebase.straight(20)
   # turnto(-70)
    turnto(0)
    drivebase.straight(-200)
    turnto(-50)
    drivebase.straight(440)
    turnto(0)
    drivebase.straight(250)
    turnto(60)
    drivebase.straight(360)
    motorattachmentright.run_target(500, -300)
    motorattachmentright.run_target(1100, 0)
    turnto(0)
    drivebase.straight(400)


    runindex += 1


# ================================ Run code, Bryan ================================
def run6() -> None:
    global runindex

    initrun(0) # initialize facing east

    wait(1200)
    motordriveleft.dc(35)
    motordriveright.dc(35)
    motorattachmentright.run_target(600, -25)
    drivebase.straight(314)
    turnto(-44.5)
    drivebase.straight(130)
    motorattachmentright.run_target(1000, 836)
    drivebase.straight(-140)
    turnto(-4)
    drivebase.straight(337)
    motorattachmentright.run_target(1700, 20)
    drivebase.straight(10)
    turnto(-75)
    drivebase.straight(340)
    turnto(46.5)
    saved = drivebase.settings()           # (straight_speed, straight_accel, turn_rate, turn_accel)
    try:
        drivebase.straight(40)
        drivebase.settings(straight_speed=115) # mm/s, pick what you want
        drivebase.straight(300)
    finally:
        drivebase.settings(*saved)             # back to normaly
    drivebase.straight(-40)
    
    drivebase.straight(-110)
    turnto(110)
    drivebase.straight(340)
    turnto(160)
    drivebase.straight(800)
#end of Bryan's run 

    runindex +=1


# ================================ Run code, Liam7 ================================
def run7() -> None:
    global runindex
    initrun(0)

    motorattachmentright.run_target(500,125)
    drivebase.straight(460)
    motorattachmentright.run_target(500,370)
    drivebase.straight(-170)
    motorattachmentright.run_target(400,-10)
    turnto(10)
    turnto(0)
    drivebase.straight(-50)
    motorattachmentright.run_target(500,400)
    turnto(-40)
    drivebase.straight(500)
    turnto(58)
    drivebase.straight(295)
    motorattachmentleft.run_target(400,-270)
    drivebase.straight(-250)
    turnto(150)
    drivebase.straight(550)

    runindex += 1

# ================================ Run code, Lincoln8 ================================

def run8() -> None:
    global runindex

    # =========================================================================
    # RUN 3: TREE OBSERVATION MISSION
    #   - Left Motor (motorattachmentleft): Controls the left forklift arm:
    #       * 0 deg              -> Left forklift all the way DOWN.
    #       * Negative (-) angle -> Lifts left forklift UP.
    #   - Right Motor (motorattachmentright): Controls the right forklift arm:
    #       * 0 deg              -> Right forklift all the way DOWN.
    #       * Positive (+) angle -> Lifts right forklift UP.
    # =========================================================================
    initrun(0)
    # print("Battery: {}% ({} mV)".format(batterypercent(), hub.battery.voltage()))

    # Save global drivebase settings (600, 500, 300, 250) and slow down the drivetrain
    # for Run 3 so the wheels don't slip and straight paths stay accurate
    # run3_saved_drive_settings = drivebase.settings()
    # drivebase.settings(
    #     straight_speed=300,         # Reduced from 600 mm/s for accurate straight driving
    #     straight_acceleration=300,  # Reduced from 500 mm/s^2 to prevent wheel slip on start/stop
    #     turn_rate=200,              # Reduced from 300 deg/s for controlled turns
    #     turn_acceleration=200,      # Reduced from 250 deg/s^2 for smooth turn starts/stops
    # )

    angle_tolerance = 5  # Angle margin (deg) within target that counts as reaching position
    # step_timer = StopWatch()

    # -------------------------------------------------------------------------
    # HELPER: Progressive Tapping Motion to Slide the Sample off the Tree Limb
    # -------------------------------------------------------------------------
    def tap_sample_off(
        tap_stages=None,
        pause_ms: int = 50,
        clear_angle: int = 175,
    ) -> None:
        """Slides the sample off the tree limb using a progressively more
        aggressive tapping motion on the left lateral arm.

        Each entry in tap_stages is:
            (retract_angle, push_angle, push_speed, torque_limit)
        - retract_angle: inward wind-up angle (-) before tapping (None = use current pos)
        - push_angle:    outward target angle (+) to slide the sample off
        - push_speed:    motor speed (deg/s) for the outward tap
        - torque_limit:  motor torque limit (mNm) for this tap
        - clear_angle:   if the arm angle reaches/exceeds this angle (+) after a push,
                         assume the sample has been removed and exit the loop early
        """
        if tap_stages is None:
            tap_stages = [
                (None, 180, 200, 500),  # Tap 1: slow, gentle push to make clean contact
                (-60,  180, 200, 550),  # Tap 2: short wind-up, light tap
                (-100, 200, 350, 650),  # Tap 3: medium wind-up, firmer tap
                (-140, 215, 450, 700),  # Tap 4: deeper wind-up, strong tap
                (-190, 215, 550, 800),  # Tap 5: full wind-up, aggressive tap
            ]

        saved_left_limits = motorattachmentleft.control.limits()
        tap_timer = StopWatch()

        def move_left_safe(speed: int, target: int) -> None:
            # Compute a safe timeout from travel distance + speed so slow taps
            # have enough time to finish, while stalled taps never hang forever
            travel_deg = abs(target - motorattachmentleft.angle())
            timeout_ms = max(600, (travel_deg * 1000) // speed + 400)
            motorattachmentleft.run_target(speed, target, wait=False)
            tap_timer.reset()
            while not motorattachmentleft.done():
                if abs(motorattachmentleft.angle() - target) <= angle_tolerance:
                    break
                if tap_timer.time() >= timeout_ms:
                    break
                wait(10)

        for tap_num, (retract_angle, push_angle, push_speed, torque) in enumerate(tap_stages, 1):
            # Smooth acceleration on early taps; full snappy acceleration on final taps
            tap_accel = saved_left_limits[1] if push_speed >= 700 else push_speed * 8
            motorattachmentleft.control.limits(saved_left_limits[0], tap_accel, torque)

            # 1. Wind up (retract inward) before striking
            if retract_angle is not None:
                retract_speed = min(push_speed, 600)
                move_left_safe(retract_speed, retract_angle)
                wait(pause_ms)

            # 2. Tap outward to progressively slide the sample along the limb
            move_left_safe(push_speed, push_angle)

            # 3. If the arm swung past clear_angle, the sample is off — stop tapping early
            current_angle = motorattachmentleft.angle()
            print("Tap {}: angle={} deg (clear >= {})".format(tap_num, current_angle, clear_angle))
            if current_angle >= clear_angle:
                print("Sample cleared! Breaking out of tap loop.")
                break

            wait(pause_ms)

        # Hold final position and restore original left motor limits for other runs
        motorattachmentleft.hold()
        motorattachmentleft.control.limits(*saved_left_limits)

    # =========================================================================
    # STAGE 1: INITIALIZE & DRIVE TO THE TREE
    # =========================================================================
    # Drive north out of base toward the tree line
    motorattachmentleft.run_target(600,-120)
    drivebase.straight(630)
    # Turn 90 deg east (right) to head toward the front of the tree
    turnto(90)
    # Drive east to position in front of the tree
    drivebase.straight(353) #310
    # Turn north (-4 deg) to square up directly facing the tree
    turnto(-4)

    # =========================================================================
    # STAGE 2: VINE PICKUP
    # =========================================================================
    # Raise the right forklift to 140 deg and drive forward 100 mm to reach the vine
    motorattachmentright.run_target(600, 120)
    drivebase.straight(106)
    # Lift right forklift up to 215 deg to hook/collect the vine
    motorattachmentright.run_target(615, 215)
    # Progressively tap the left lateral arm outward to slide the sample off the tree limb
    tap_sample_off()
    motorattachmentright.run_target(615, 215)
    wait(500)
    #lower to free up 
    motorattachmentright.run_target(600, 60)

    # # motorattachmentright.run_target(600, 0)
    # # Back up 115 mm to clear the vine and reposition in front of the observation deck
    drivebase.straight(-115)
    # # Lift up arms above ground to avoid vine and get below red lifting rods.
    motorattachmentright.run_target(600, 350)
    # # Lower both forks to 0 deg first to reset gear slack
    
    # # =========================================================================
    # # STAGE 3: RETURN TRIP HOME
    # # =========================================================================
    turnto(-90)
    drivebase.straight(345)
    turnto(-180)
    drivebase.straight(500)
    runindex += 1 # increment run index so next run is run 9



# ================================ Image bitmaps ================================ 


digits = [
    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,0,1,0,0],
            [0,1,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,0,0,1,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,0,1,0,0],
            [0,1,0,0,0],
            [0,1,0,0,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,
    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,
]

icons = {
   "battery":  Matrix([[1,1,1,1,0],
                       [1,0,0,1,1],
                       [1,1,1,1,0],
                       [0,0,0,0,0],
                       [0,0,0,0,0]]) * 100,
}

# ================================ Master program ================================

# You can add more runs by adding another entry in the list below
runindex: int = 0
runs = [ # [Icon, Callback]
    [digits[1], run1],
    [digits[2], run2],
    [digits[3], run3],
    [digits[4], run4],
    [digits[5], run5],
    [digits[6], run6],
    [digits[7], run7],
    [digits[8], run8],
    [Icon.ARROW_RIGHT, cross],
    [icons["battery"], batteryinfo]
]
numruns: int = len(runs)

# Program is ready
hub.speaker.beep(900, 100)

while True:
    stopmotors()

    # Show selection
    hub.light.on(Color.GREEN)
    hub.display.icon(runs[runindex][0])

    # Wait for button press
    buttons = set()
    while not any(buttons): buttons = hub.buttons.pressed()

    if Button.CENTER in buttons:
        # "Run selected" pressed
        hub.speaker.beep(1100, 50)

        # Wait for button released
        while any(hub.buttons.pressed()): pass
        hub.light.on(Color.WHITE)
        hub.display.off()

        try:
            # Do selected run
            runs[runindex][1]()
            stopmotors()
            hub.speaker.beep(800, 100)
            hub.speaker.beep(2000, 100)

        except BaseException as err:
            # An error happened
            if catcherr(err): raise # It was the abort button in the IDE, so end the program

        runindex %= numruns
        hub.system.set_stop_button((Button.BLUETOOTH))
        while Button.CENTER in hub.buttons.pressed(): pass

    elif Button.RIGHT in buttons:
        # "Next" pressed
        runindex = (runindex + 1) % numruns
        wait(200)
        hub.speaker.beep(600, 50)

    elif Button.LEFT in buttons:
        # "Previous" pressed
        runindex = (runindex + numruns - 1) % numruns
        wait(200)
        hub.speaker.beep(550, 50)
    
