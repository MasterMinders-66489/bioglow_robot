# ==============================================================================
# Omar - Mission 01: Drone Survey & Mission 02: Exploding Seeds
# ==============================================================================
from pybricks.tools import wait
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
    #motorattachmentright.dc(-30)
    initrun(0)
    #motorattachmentright.stop()

    # forge mission
    drivebase.straight(581)
    '''
    motorattachmentleft.run_target(900, 270)
    turnto(90)
    drivebase.straight(-90)
    # lifting millstone mission
    #motorattachmentleft.run_target(950, 760)
    '''
    '''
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
    '''

# Aliases so both work
run_Omar = run
run3 = run
