from robotClasses import Robot
from behaviorClasses import PIDController
from time import sleep, time
import atexit
import logging
from threading import Thread


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Drive_Distance")

robot = Robot(3.35, 13.5, 20, 4, 19, 26, 13, 0x6f, 0, 1, 17, 27, 5, 6)        # Wheel radius in cm
pid = PIDController(0.1, 0.2, 0)


#robot.DriveDistance(75, 147, pid, 50)
#robot.Turn(90, 20, pid, 50)
# leftDistance, rightDistance = robot.TurnPID(-170, 30)
# ratio = leftDistance/rightDistance
# speed = 25
# lfThread = Thread(target=robot.lfM.runMotorPID, args=(robot.lfEncoder, speed*ratio, leftDistance))
# rfThread = Thread(target=robot.rfM.runMotorPID, args=(robot.rfEncoder, speed, rightDistance))
# lbThread = Thread(target=robot.lbM.runMotorPID, args=(robot.lbEncoder, speed*ratio, leftDistance))
# rbThread = Thread(target=robot.rbM.runMotorPID, args=(robot.rbEncoder, speed, rightDistance))
# lfThread.start()
# rfThread.start()
# lbThread.start()
# rbThread.start()

#robot.sharpLeft(40, 1.8)
robot.sharpLeft(40, 2.2)
