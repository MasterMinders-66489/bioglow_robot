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
run6 = run
run6_Liam = run
