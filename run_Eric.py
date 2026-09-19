# ==============================================================================
# Eric - Mission 15: Biocentric Architecture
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
    initrun(0) # initialization facing north

    motorattachmentright.run_target(1110, 500) # 1110 is max speed 500 is up direction, starts from 0
    drivebase.straight(280)
    for _ in range(2): # number of bang bang - 1
        motorattachmentright.run_target(1110, 0) # 0 is down 
        motorattachmentright.run_target(1110, 500) # 500 is up
    motorattachmentright.run_target(1110, 0) # bang down again before turning
    turnto(-90) # going to west 90
    motorattachmentright.run_target(1110, 500) # take it up to hit the basket
    drivebase.straight(430)
    turnto(-20) # turn to face the basket pole
    motorattachmentright.run_target(1110, 0) # bang the basket
    motorattachmentright.run_target(1110, 500)
    drivebase.straight(-46)
    turnto(-10) # adjust position to face the hook
    motorattachmentleft.run_target(1110, 720) # drop down left fork to grab the ring
    drivebase.straight(-30) # drive back with the ring
    turnto(-80) # go home
    drivebase.straight(-600)

# Aliases so both work
run_Eric = run
run4 = run
