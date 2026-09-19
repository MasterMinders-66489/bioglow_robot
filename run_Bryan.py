# ==============================================================================
# Bryan - Mission 06: Leafcutter Frenzy, Mission 07: Humongous Fungus & Mission 11: Window to the Past
# ==============================================================================
from robot import (
    hub,
    drivebase,
    motorattachmentleft,
    turnto,
    initrun,
    stopmotors,
)

def run() -> None:
    drivebase.settings(900, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration

    initrun(0) # initialization facing north
    drivebase.straight(250)
    turnto(-90) # going to west 90
    drivebase.straight(740)
    turnto(-46) # going to east 15
    drivebase.straight(113)
    motorattachmentleft.run_target(1110, 300) # 500 is up
    turnto(-25) # going to east 15
    turnto(-44)
    motorattachmentleft.run_target(1110, 500)
    drivebase.straight(100)
    drivebase.straight(-180)
    turnto(-80) # going to east 90
    drivebase.straight(550)
    turnto(-140) # going to east
    drivebase.straight(250)

# Aliases so both work
run_Bryan = run
run5 = run
