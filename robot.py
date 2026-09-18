from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, Matrix

# Hub setup
hub = PrimeHub()
hub.system.set_stop_button((Button.BLUETOOTH))

# Robot configuration
motorattachmentleft = Motor(Port.C)
motorattachmentright = Motor(Port.D)
motorattachmentleft.control.limits(1110, 20000, 200) # speed, acceleration, torque
motorattachmentright.control.limits(1110, 20000, 200)

motordriveleft = Motor(Port.B, Direction.CLOCKWISE)
motordriveright = Motor(Port.A, Direction.CLOCKWISE)
drivebase = DriveBase(motordriveleft, motordriveright, wheel_diameter=56, axle_track=81.5)
drivebase.use_gyro(True)
print(drivebase.settings(), drivebase.heading_control.pid())
drivebase.settings(600, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
drivebase.heading_control.pid(21000, 2000, 1000, 2, 7) # kp, ki, kd, integral_deadzone, integral_rate

# Wait for IMU to calibrate
hub.light.on(Color.RED)
while not hub.imu.ready():
    pass
hub.light.on(Color.MAGENTA)

# ================================ Helper functions ================================

def stopmotors() -> None:
    """Stops all motors to coast."""
    motorattachmentleft.stop()
    motorattachmentright.stop()
    drivebase.stop()

def turnto(angle, radius = 0, then = Stop.HOLD) -> None:
    """Turns to the specified absolute angle.

    Arguments:
        angle (deg): The target angle
        radius (mm): The radius of the curve
        then (Stop): What to do after finishing the movement
    """
    angletoturn = angle - hub.imu.heading()
    if radius == 0:
        drivebase.turn(angletoturn, then=then)
    else:
        drivebase.curve(radius, -angletoturn if radius < 0 else angletoturn, then=then)

def initrun(angle) -> None:
    """Starts the run by ramming backward into the wall.

    Arguments:
        angle (deg): The angle the robot is initially facing
    """
    hub.system.set_stop_button((Button.CENTER))

    # Drive backwards a bit, unregulated
    # motordriveleft.dc(-50)
    # motordriveright.dc(-50)
    wait(300)
    drivebase.brake()

    # Reset angles
    motordriveleft.reset_angle(0)
    motordriveright.reset_angle(0)
    drivebase.reset()
    hub.imu.reset_heading(angle)
    motorattachmentleft.reset_angle(0)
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

def batterypercent():
    v = hub.battery.voltage() / 1000.0
    c = -59 * v ** 2 + 1015.9 * v - 4271
    return round(c)

def batteryinfo() -> None:
    hub.system.set_stop_button((Button.CENTER))
    hub.display.text("%{}".format(batterypercent()))
