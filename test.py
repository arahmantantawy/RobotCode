from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 13.5, 40, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm
pid = PIDController(2, 0.1, 0)

#robot.Turn(90, 30, pid, 40)
#robot.Turn(90, 35, pid, 50)

# robot.rfM.runMotor(40)
# while robot.rfEncoder.pulse_count < 30:
#     sleep(0.01)
#     print(robot.rfEncoder.pulse_count)
#     continue

robot.turnLeft(50)