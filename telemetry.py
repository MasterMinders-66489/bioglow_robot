from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction, Button, Color
from pybricks.tools import wait

# Initialize Hub
hub = PrimeHub()

# Initialize Motors (matching robot configuration)
try:
    motordriveleft = Motor(Port.A, Direction.COUNTERCLOCKWISE)
except Exception:
    motordriveleft = None

try:
    motordriveright = Motor(Port.B)
except Exception:
    motordriveright = None

try:
    motorattachmentleft = Motor(Port.C)
except Exception:
    motorattachmentleft = None

try:
    motorattachmentright = Motor(Port.D)
except Exception:
    motorattachmentright = None

print("\n" + "=" * 60)
print("🤖 BioGlow Live Sensor & Telemetry Dashboard")
print("Move the robot or attachments by hand to read values.")
print("Press CENTER button to reset gyro/motor angles.")
print("Press Bluetooth button or Ctrl+C in terminal to stop.")
print("=" * 60 + "\n")

hub.light.on(Color.CYAN)

while True:
    # Check if center button is pressed to zero-out / reset
    if Button.CENTER in hub.buttons.pressed():
        hub.imu.reset_heading(0)
        if motordriveleft: motordriveleft.reset_angle(0)
        if motordriveright: motordriveright.reset_angle(0)
        if motorattachmentleft: motorattachmentleft.reset_angle(0)
        if motorattachmentright: motorattachmentright.reset_angle(0)
        hub.speaker.beep(1000, 100)
        print("\n>>> Angles reset to 0 <<<\n")
        while any(hub.buttons.pressed()):
            wait(50)

    # Read Gyro / IMU
    heading = hub.imu.heading()
    pitch, roll = hub.imu.tilt()

    # Read Motors
    dl_ang = motordriveleft.angle() if motordriveleft else 0
    dr_ang = motordriveright.angle() if motordriveright else 0
    al_ang = motorattachmentleft.angle() if motorattachmentleft else 0
    ar_ang = motorattachmentright.angle() if motorattachmentright else 0

    # Read Battery
    battery_mv = hub.battery.voltage()

    # Print formatted telemetry line
    print(
        "Heading: {:6.1f}° | Drive: L={:5d}° R={:5d}° | Attach: L={:5d}° R={:5d}° | Batt: {:.2f}V".format(
            heading, dl_ang, dr_ang, al_ang, ar_ang, battery_mv / 1000.0
        )
    )

    wait(150)
