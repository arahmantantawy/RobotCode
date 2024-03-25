#code to drive straight and avoid obstacles

from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 13.5, 20, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm
pid = PIDController(0.1, 0.2, 0)


while True:
    robot.straight(50)

    left = robot.sensor_l.distance 
    right = robot.sensor_r.distance

    if left < 0.4:
            robot.sharpRight(40)
            sleep(1.2)
            robot.straight(40)
            sleep(0.25)
            robot.sharpLeft(40)
            sleep(1.5)

    elif right < 0.4:
            robot.sharpLeft(40)
            sleep(1.5)
            robot.straight(40)
            sleep(0.25)
            robot.sharpRight(40)
            sleep(1.5)

