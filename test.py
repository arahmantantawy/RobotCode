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
lfThread = Thread(target=robot.lfM.runMotorPID, args=(robot.lfEncoder, 27, 200))
rfThread = Thread(target=robot.rfM.runMotorPID, args=(robot.rfEncoder, 27, 200))
lbThread = Thread(target=robot.lbM.runMotorPID, args=(robot.lbEncoder, 27, 200))
rbThread = Thread(target=robot.rbM.runMotorPID, args=(robot.rbEncoder, 27, 200))
lfThread.start()
rfThread.start()
lbThread.start()
rbThread.start()


# robot.lfM.runMotorPID(robot.lfEncoder, 27, 100)
# robot.rfM.runMotorPID(robot.rfEncoder, 27, 100)
# robot.lbM.runMotorPID(robot.lbEncoder, 27, 100)
# robot.rbM.runMotorPID(robot.rbEncoder, 27, 100)