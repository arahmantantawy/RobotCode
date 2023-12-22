from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 13.5, 20, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm
pid = PIDController(0.1, 0.2, 0)

# Write code to follow a predetermined path (Page 145)

# Write code for obstacle avoidance (Page 176)

# Write code to sweep using camera and recording a video (Page 237 but for ultrasonic sensor)

#################################################
# Write code to control the speed of the wheels (PID code already included in behaviorClasses)

#stopTime = time() + 10
#distance = 100

#robot.DriveDistance(distance, distance, pid, 50)
#pid.Reset()
#robot.Turn(90, 30, pid)
#robot.straight(50)
robot.straight(100)
#robot.turnLeft(50)
sleep(2)

################################################
# 
