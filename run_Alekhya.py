# ==============================================================================
# Alekhya - Mission 04: Lucky Leaves & Mission 05: Reaching Roots
# ==============================================================================
from pybricks.tools import wait
from robot import (
    hub,
    drivebase,
    motordriveleft,
    motordriveright,
    motorattachmentleft,
    motorattachmentright,
    turnto,
    initrun,
    stopmotors,
)

def run() -> None:
    initrun(90) # initialize facing east

    # shipwreck mission
    motorattachmentleft.run_target(500, -400, wait = False)
    wait(100)
    drivebase.straight(542)
    drivebase.straight(-125)
    drivebase.straight(200)
    motordriveleft.dc(40)
    motordriveright.dc(30)
    wait(1500)
    drivebase.brake()
    # bang for crane
    motorattachmentleft.run_target(600, -75, wait = False)
    motorattachmentleft.run_target(600, -200)
    for _ in range(15):
        motorattachmentleft.run_target(600, -75)
        motorattachmentleft.run_target(600, -200)
    #
    motorattachmentleft.run_target(600, -365)
    drivebase.straight(-700)

# Aliases so both work
run_Alekhya = run
run1 = run
