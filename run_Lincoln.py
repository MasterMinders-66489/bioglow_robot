# ==============================================================================
# Lincoln - Mission 08: Tangled & Mission 09: Research Platform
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

    # brush mission
    motorattachmentright.run_target(1110, 145)
    drivebase.straight(680)
    drivebase.straight(-160)
    drivebase.straight(150)
    # topsoil mission
    turnto(-30)
    drivebase.straight(175)
    motorattachmentright.run_target(1110, 610)
    drivebase.straight(-140)
    # minecart mission
    turnto(70)
    drivebase.straight(245)
    motorattachmentleft.run_target(350, 610)
    turnto(100)
    drivebase.straight(-150)
    turnto(210)
    drivebase.straight(700)

# Aliases so both work
run_Lincoln = run
run2 = run
