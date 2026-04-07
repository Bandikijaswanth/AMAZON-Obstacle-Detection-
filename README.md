# AMAZON-Obstacle-Detection-
AIM

To implement an obstacle detection system that stops the robot when an object is detected within a predefined safe distance.

PROCEDURE
Initialize the obstacle distance value
Read depth/distance input from sensor
Compare the distance with threshold (0.5 m)
If distance < 0.5 m, set velocity to zero
Otherwise, allow robot to move
Display the output status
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

# Output
print("Status:", status)
OUTPUT

Status: Robot Halted Safely

RESULT

The robot successfully stops when an obstacle is detected within 0.5 m, ensuring safe navigation in a warehouse environment.
