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

lfThread = Thread(target=robot.lfM.runMotorPID, args=(robot.lfEncoder, 27, 100))
rfThread = Thread(target=robot.rfM.runMotorPID, args=(robot.rfEncoder, 27, 100))
lbThread = Thread(target=robot.lbM.runMotorPID, args=(robot.lbEncoder, 27, 100))
rbThread = Thread(target=robot.rbM.runMotorPID, args=(robot.rbEncoder, 27, 100))
logThread = Thread(target=robot.LogDistances)
logThread.daemon = True
lfThread.start()
rfThread.start()
lbThread.start()
rbThread.start()
logThread.start()