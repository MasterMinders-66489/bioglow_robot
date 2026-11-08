from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, Matrix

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
    drivebase.straight(500)
    drivebase.straight(-500)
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
    drivebase.straight(475)  # faster speed to cross the field
    drivebase.straight(-475)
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
    motorattachmentleft.run_target(1100, 170, wait=False)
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
    drivebase.straight(350)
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
    drivebase.straight(200)
    turnto(50)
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
        drivebase.settings(straight_speed=217) # mm/s, pick what you want
        drivebase.straight(500)
    finally:
        drivebase.settings(*saved)             # back to normaly
    drivebase.straight(-40)
    drivebase.straight(80)
    drivebase.straight(-130)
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
    print("Battery: {}% ({} mV)".format(batterypercent(), hub.battery.voltage()))

    # Save global drivebase settings (600, 500, 300, 250) and slow down the drivetrain
    # for Run 3 so the wheels don't slip and straight paths stay accurate
    run3_saved_drive_settings = drivebase.settings()
    drivebase.settings(
        straight_speed=300,         # Reduced from 600 mm/s for accurate straight driving
        straight_acceleration=300,  # Reduced from 500 mm/s^2 to prevent wheel slip on start/stop
        turn_rate=200,              # Reduced from 300 deg/s for controlled turns
        turn_acceleration=200,      # Reduced from 250 deg/s^2 for smooth turn starts/stops
    )

    angle_tolerance = 5  # Angle margin (deg) within target that counts as reaching position
    step_timer = StopWatch()

    # -------------------------------------------------------------------------
    # HELPER: Dual-Motor Observation Deck Lift with Forward Drive Assist
    # -------------------------------------------------------------------------
    def liftobservationdeck(
        target_angle: int = 620,
        left_target_angle: int = -620,
        total_distance_mm: float = 75,
        steps: int = 8,
        lift_speed: int = 350,
        drive_speed: int = 100,
        step_timeout_ms: int = 800,
        lift_torque: int = 800,
    ) -> None:
        """Lifts BOTH the left and right forklift attachments simultaneously while
        slowly driving forward in small steps so both attachment motors and the
        drivebase wheels work together to push the observation deck up.
        """
        # 1. Save current drivebase and motor torque settings so other runs are not affected
        saved_settings = drivebase.settings()
        saved_right_limits = motorattachmentright.control.limits()
        saved_left_limits = motorattachmentleft.control.limits()

        # 2. Slow down the drivebase and boost torque to 800 mNm (full power) on BOTH fork motors
        drivebase.settings(straight_speed=drive_speed)
        motorattachmentright.control.limits(saved_right_limits[0], saved_right_limits[1], lift_torque)
        motorattachmentleft.control.limits(saved_left_limits[0], saved_left_limits[1], lift_torque)

        # 3. Calculate how much each fork needs to rotate and how far to drive per step
        start_right = motorattachmentright.angle()
        start_left = motorattachmentleft.angle()
        right_span = target_angle - start_right
        left_span = left_target_angle - start_left
        step_dist = total_distance_mm / steps

        print(
            "=== Lifting Observation Deck (Dual Motor): right={}->{} deg, left={}->{} deg, forward={} mm in {} steps ===".format(
                start_right, target_angle, start_left, left_target_angle, total_distance_mm, steps
            )
        )

        # 4. Step-by-step coordinated lift + forward drive loop
        for step in range(1, steps + 1):
            next_right = round(start_right + (right_span * step) / steps)
            next_left = round(start_left + (left_span * step) / steps)

            # Step A: Start lifting BOTH right (+) and left (-) forklifts simultaneously (non-blocking)
            motorattachmentright.run_target(lift_speed, next_right, wait=False)
            motorattachmentleft.run_target(lift_speed, next_left, wait=False)

            # Step B: Drive forward slowly AT THE SAME TIME so the wheels help push the deck up
            if step_dist != 0:
                drivebase.straight(step_dist)

            # Step C: Wait up to step_timeout_ms for both forklifts to finish reaching this step's angle
            step_timer.reset()
            while not (motorattachmentright.done() and motorattachmentleft.done()):
                right_ok = abs(motorattachmentright.angle() - next_right) <= angle_tolerance
                left_ok = abs(motorattachmentleft.angle() - next_left) <= angle_tolerance
                if right_ok and left_ok:
                    break
                if step_timer.time() >= step_timeout_ms:
                    break
                if motorattachmentright.stalled() and motorattachmentleft.stalled():
                    break
                wait(10)

            print(
                "[Deck Step {}/{}] right={}/{} deg | left={}/{} deg | step_drive={} mm".format(
                    step,
                    steps,
                    motorattachmentright.angle(),
                    next_right,
                    motorattachmentleft.angle(),
                    next_left,
                    round(step_dist, 1),
                )
            )

        # 5. Final push on both motors to ensure they reach full target height
        motorattachmentright.run_target(lift_speed, target_angle, wait=False)
        motorattachmentleft.run_target(lift_speed, left_target_angle, wait=False)
        step_timer.reset()
        while not (motorattachmentright.done() and motorattachmentleft.done()):
            right_ok = abs(motorattachmentright.angle() - target_angle) <= angle_tolerance
            left_ok = abs(motorattachmentleft.angle() - left_target_angle) <= angle_tolerance
            if right_ok and left_ok:
                break
            if step_timer.time() >= step_timeout_ms:
                break
            if motorattachmentright.stalled() and motorattachmentleft.stalled():
                break
            wait(10)

        # 6. Hold both forks at the top and restore original torque & speed settings for the next runs
        motorattachmentright.hold()
        motorattachmentleft.hold()
        motorattachmentright.control.limits(*saved_right_limits)
        motorattachmentleft.control.limits(*saved_left_limits)
        drivebase.settings(*saved_settings)

    # =========================================================================
    # STAGE 1: INITIALIZE & DRIVE TO THE TREE
    # =========================================================================
    # Drive north out of base toward the tree line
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
    motorattachmentleft.run_target(600, -120)
    drivebase.straight(100)
    # # Lift right forklift up to 280 deg to hook/collect the vine, then lower back to 0 deg
    motorattachmentright.run_target(600, 215)
    wait(500)
    #lower to free up 
    motorattachmentright.run_target(600, 60)

    # # motorattachmentright.run_target(600, 0)
    # # # Back up 115 mm to clear the vine and reposition in front of the observation deck
    # drivebase.straight(-115)
    # # Lift up arms above ground to avoid vine and get below red lifting rods.
    # # Lower both forks to 0 deg first to reset gear slack
    # motorattachmentleft.run_target(600, 0, wait=False)
    # motorattachmentright.run_target(600, 0)

    # # =========================================================================
    # # STAGE 3: LIFT THE OBSERVATION DECK (DUAL MOTOR + DRIVE ASSIST)
    # # =========================================================================
    # # Position both left (-60 deg) and right (+60 deg) forks at entry height so they
    # # clear the vine and align right underneath the observation deck's red lifting rods
    # motorattachmentleft.run_target(600, -60, wait=False)
    # motorattachmentright.run_target(600, 60)

    # # Drive forward 95 mm to slide both left and right forks under the red lifting rods
    # drivebase.straight(110)

    # # Lift both forks simultaneously (right -> +620 deg, left -> -620 deg) while creeping
    # # forward 75 mm in 8 steps so both motors and the drive wheels lift the observation deck
    # liftobservationdeck(
    #     target_angle=620,        # Right forklift target angle (+ is up, deg)
    #     left_target_angle=-620,  # Left forklift target angle (- is up, deg)
    #     total_distance_mm=75,    # Forward distance while lifting (mm)
    #     steps=8,                 # Number of coordinated lift + drive steps
    #     lift_speed=350,          # Forklift lifting speed (deg/s)
    #     drive_speed=100,         # Slow forward drive speed (mm/s)
    # )

    # Restore global drivebase settings (600, 500, 300, 250) for subsequent runs
    drivebase.settings(*run3_saved_drive_settings)

    # runindex += 1 # increment run index so next run is run 9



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
    
