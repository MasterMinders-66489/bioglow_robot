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

def run2() -> None: #eric's run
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
    drivebase.turn(82)
    drivebase.straight(-105)
    drivebase.turn(90)
    drivebase.straight(-55)
    drivebase.turn(10)
    drivebase.straight(500)
    drivebase.turn(-80)
    drivebase.straight(1000)
  

  

    runindex += 1


def cross() -> None:
    global runindex
    #drivebase.settings(1000, 1000, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
    initrun(90)
    drivebase.straight(475)  # faster speed to cross the field
    drivebase.straight(-475)
    #drivebase.settings(600, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
    runindex += 1
    
def run3() -> None: #Omar's run
    global runindex
    
    #motorattachmentright.dc(-30)
    initrun(0)
    #motorattachmentright.stop()
    
    # forge mission
    drivebase.straight(581)
    
    motorattachmentleft.run_target(900, 270)
    turnto(90)
    drivebase.straight(-90)
    # lifting millstone mission
    #motorattachmentleft.run_target(950, 760)
    
    
    wait(800)
    drivebase.straight(70)
    motorattachmentleft.run_target(1110, 10)
    drivebase.straight(-146.4)
    motorattachmentright.run_target(1110, 180)
    turnto(7)
    # flip structure floor mission
    drivebase.straight(158)
    hub.speaker.beep(2400, 100)
    turnto(-62)
    hub.speaker.beep(2000, 100)
    motorattachmentright.run_target(1110, 0, wait = False)
    turnto(-66)
    drivebase.straight(490)
    turnto(-42)
    # backoff into market
    drivebase.straight(-460)
    drivebase.straight(270)
    turnto(-66)
    drivebase.straight(-530)
    turnto(-13)
    drivebase.straight(-960)
    
    
    runindex += 1 # increment run index so next run is run 4

def run4() -> None:
    global runindex

    initrun(0) # initialization facing north

    motorattachmentright.run_target(1110, 500) #1110 is max speed 500 is up direction, starts from 0
    drivebase.straight(280)
    for _ in range(2): # number of bang bang - 1
        motorattachmentright.run_target(1110, 0) # 0 is down 
        motorattachmentright.run_target(1110, 500) # 500 is up
    motorattachmentright.run_target(1110, 0) # bang down again before turning
    turnto(-90) # going to west 90
    motorattachmentright.run_target(1110, 500) # take it up to hit the basket
    drivebase.straight(430)
    turnto(-20) # turn to face the basket pole
    motorattachmentright.run_target(1110, 0) # bang the bsket
    motorattachmentright.run_target(1110, 500)
    drivebase.straight(-46)
    turnto(-10) # adjust position to face the hook
    motorattachmentleft.run_target(1110, 720) # drop down left fork to grab the ring
    drivebase.straight(-30) # drive back with the ring
    turnto(-80) # go home
    drivebase.straight(-600)

    runindex += 1

    

def run5() -> None:
    global runindex
    #drivebase.settings(900, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration

    initrun(0) #initialization facing north
    drivebase.straight(250)
    turnto(-90) #going to west 90
    drivebase.straight(740)
    turnto(-46) #going to east 15
    drivebase.straight(113)
    motorattachmentleft.run_target(1110, 300) # 500 is up
    turnto(-25) #going to east 15
    turnto(-44)
    motorattachmentleft.run_target(1110, 500)
    drivebase.straight (100)
    drivebase.straight (-180)
    turnto(-80) #going to east 90
    drivebase.straight(550)
    turnto(-140) #going to east
    drivebase.straight(250)

    runindex += 1 #increment run index so next run is run 5

#________Omar's Mission 2 exploring seeds. (run 6)___________________________
def run6() -> None: 
    global runindex

    initrun6(0)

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
    runindex += 1

#_______________Omar's Mission 1 Drone Survey (run 7)____________________________________
def run7() -> None: #run7 Mission #1 Drone Survey Omar's run
    global runindex

    initrun6(0)
    motorattachmentleft.run_target(800, 550)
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

#________Alekhya's Missions flip the rock & Lucky Leaves. (run 8)___________________________
def run8() -> None:
    global runindex

    initrun(0)
    motordriveleft.dc(35)
    motordriveright.dc(35)

    # <<<< Your code for run 6 goes here <<<<
    drivebase.straight(500)
    drivebase.straight(-350)
    turnto(30)
    drivebase.straight(550)
    turnto(-33)
    drivebase.straight(380)
    motorattachmentright.run_target(100,120)
    drivebase.straight(-440)
    turnto(33)
    drivebase.straight(-690)

    runindex += 1

    
def run9() -> None:
    global runindex
    initrun(0)

    motorattachmentright.run_target(500,125)
    drivebase.straight(460)
    motorattachmentright.run_target(500,370)
    drivebase.straight(-170)
    motorattachmentright.run_target(400,-10)
    drivebase.straight(-50)
    motorattachmentright.run_target(500,400)
    turnto(-40)
    drivebase.straight(500)
    turnto(60)
    drivebase.straight(295)
    motorattachmentleft.run_target(400,-270)
    drivebase.straight(-250)
    turnto(150)
    drivebase.straight(550)

    runindex += 1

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
    [Icon.ARROW_RIGHT, cross],
    [digits[3], run3],
    [digits[4], run4],
    [digits[5], run5],
    [digits[6], run6],
    [digits[7], run7],
    [digits[8], run8],
    [digits[9], run9],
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
    
