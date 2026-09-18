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

# Alias run6 to run so both work
run6 = run
