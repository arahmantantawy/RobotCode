import robotClasses
import time

leftMotor = EngineLeft()
rightMotor = EngineRight()

leftMotor.MotorRun('fwd', 50)
rightMotor.MotorRun('fwd', 50)

time.sleep(2)

leftMotor.MotorRun('fwd', 50)
rightMotor.MotorRun('back', 50)

time.sleep(2)