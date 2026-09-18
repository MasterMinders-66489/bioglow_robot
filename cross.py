from robot import drivebase, initrun

def run() -> None:
    drivebase.settings(1000, 1000, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration
    initrun(90)
    drivebase.straight(475)  # faster speed to cross the field
    drivebase.straight(-475)
    drivebase.settings(600, 500, 300, 250) # straight_speed, straight_acceleration, turn_rate, turn_acceleration

# Alias cross to run so both work
cross = run
