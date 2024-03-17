from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 13.5, 20, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm

#robot.straight(50)
robot.sweepPan(10)
robot.sweepTilt(10)