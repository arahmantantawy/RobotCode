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
# turning
robot.DriveDistance(100,100,pid)
sleep(1)
robot.DriveDistance(40, 80,pid)
sleep(1)

# Code for obstacle avoidance (Page 176)
# while True:
#     robot.straight(50)
#     sleep(0.1)
#     lObject = robot.sensor_l.distance
#     rObject = robot.sensor_r.distance
#     print(lObject, rObject)	
#     if lObject < 0.4:
#         print("left object detected")
#         robot.turnRight(50)
#         sleep(1)
#         # I can add code here to return to the same original straight line
#     if rObject < 0.4:
#         print("Right object detected")
#         robot.turnLeft(50)
#         sleep(1)
        # I can add code here to return to the same original straight line


# Write code to sweep using camera and recording a video (Page 237 but for ultrasonic sensor)

#################################################
# Write code to control the speed of the wheels (PID code already included in behaviorClasses)


#stopTime = time() + 10
#distance = 100
#robot.DriveDistance(distance, distance, pid, 50)
#pid.Reset()
#robot.Turn(90, 30, pid)
#robot.straight(50)
#sleep(1)
#robot.turnRight(50)
#sleep(2)
#robot.turnLeft(50)
#sleep(2)
#robot.sharpLeft(50)
#sleep(1)
#robot.straight(50)
#sleep(1)




################################################
# 

#code to reset camera position
