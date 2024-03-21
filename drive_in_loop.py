from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 13.5, 20, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm
pid = PIDController(0.1, 0.2, 0)

# robot.straight(50)
# sleep(3)
# robot.turnRight(50)
# sleep(3)
# robot.straight(50)
# sleep(3)
# robot.turnRight(50)
# sleep(3)
# robot.straight(50)
# sleep(3)
# robot.turnRight(50)
# sleep(3)
# robot.straight(50)
# sleep(3)
# robot.turnRight(50)
# sleep(3)

robot.DriveDistance(100, 100, pid, 50)
robot.DriveDistance(80, 40, pid, 50)
robot.DriveDistance(100, 100, pid, 50)
robot.DriveDistance(80, 40, pid, 50)
robot.DriveDistance(100, 100, pid, 50)
robot.DriveDistance(80, 40, pid, 50)
robot.DriveDistance(100, 100, pid, 50)

