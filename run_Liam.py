# ==============================================================================
# Liam - Mission 12: Forest Elder & Mission 13: Keystone Species
# ==============================================================================
from robot import (
    hub,
    drivebase,
    motorattachmentleft,
    motorattachmentright,
    turnto,
    initrun,
    stopmotors,
)

def run() -> None:
    initrun(0)

    # <<<< Your code for run 6 goes here <<<<
    drivebase.straight(200)
    drivebase.straight(-200)

# Aliases so both work
run_Liam = run
run6 = run
