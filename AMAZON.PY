CODE
# Input value
distance = 0.35   # in meters

# Initial velocity
velocity = 1      # assume robot is moving

# Obstacle detection logic
if distance < 0.5:
    velocity = 0
    status = "Robot Halted Safely"
else:
    status = "Robot Moving"

