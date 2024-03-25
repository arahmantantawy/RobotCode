from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging
from threading import Thread

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 6.75, 20, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm
pid = PIDController(2, 0.1, 0)

#robot.Turn(90, 30, pid, 40)
#robot.Turn(90, 35, pid, 50)

#robot.lfM.runMotor(15)
# robot.straight(15)
# sleep(1.35)
# while robot.rfEncoder.pulse_count < 38:
#     sleep(0.01)
#     #print(robot.rfEncoder.pulse_count)
#     continue

#robot.turnLeft(50)

#Move straight 100cm
# for segment in range(4):
#     print("Driving straight...........")
#     robot.driveRobotPID(20, 20, 100, 100)
#     sleep(2)
#     print("Turning right...........")
#     robot.turnRobotPID(90, 30, 3)
#     sleep(2)

#robot.driveRobotPID(20, 20, 100, 100)
robot.turnRobotPID(90, 100, 5)
