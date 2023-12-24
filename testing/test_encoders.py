#!/usr/bin/python

import logging
import time
import sys
sys.path.insert(0, '/home/arahman/Documents/RobotCode')

#from pid_controller import PIController
from robotClasses import *




lM = Motor(3)
rM = Motor(1)
lWheel = Wheel(3.35)
rWheel = Wheel(3.35)
lFlyWheel = FlyWheel(20)
rFlyWheel = FlyWheel(20)
lEncoder = EncoderSensor(4)
lEncoder.LinkFlyWheel(lFlyWheel)
lEncoder.LinkWheel(lWheel)
rEncoder = EncoderSensor(26)
rEncoder.LinkWheel(rWheel)
rEncoder.LinkFlyWheel(rFlyWheel)

lbM = Motor(4)
rbM = Motor(2)
lbWheel = Wheel(3.35)
rbWheel = Wheel(3.35)
lbFlyWheel = FlyWheel(20)
rbFlyWheel = FlyWheel(20)
lbEncoder = EncoderSensor(19)
lbEncoder.LinkFlyWheel(lbFlyWheel)
lbEncoder.LinkWheel(lbWheel)
rbEncoder = EncoderSensor(13)
rbEncoder.LinkWheel(rbWheel)
rbEncoder.LinkFlyWheel(rbFlyWheel)


logger = logging.getLogger("straight-line ")
logging.basicConfig(level=logging.INFO)
logging.getLogger("pid_controller").setLevel(logging.DEBUG)




# pid = PIController(proportional_constant=5, integral_constrant=0.3)

stop_at_time = time.time() + 3

speed = 50

atexit.register(lM.turn_off_motor)
atexit.register(rM.turn_off_motor)
atexit.register(lbM.turn_off_motor)
atexit.register(rbM.turn_off_motor)

while time.time() < stop_at_time:
    time.sleep(0.5)
    left = lEncoder.pulse_count
    #print(left)
    leftback = lbEncoder.pulse_count
    right = rEncoder.pulse_count
    rightback = rbEncoder.pulse_count
    #print(right)
    #error = left - right
    #adjustment = pid.get_value(error)
    #right_speed = int(speed + adjustment)
    #left_speed = int(speed - adjustment)
    logger.info(f"Left: {lEncoder.getDistance()} leftback: {lbEncoder.getDistance()} ")
    logger.info(f"right: {rEncoder.getDistance()} Rightback: {rbEncoder.getDistance()} ")
    #logger.debug(f"error: {error} adjustment: {adjustment:.2f}")
    #logger.info(f"left: {left} right: {right}, left_speed: {left_speed} right_speed: {right_speed}")
    lM.runMotor(speed)
    rM.runMotor(speed)
    rbM.runMotor(speed)
    lbM.runMotor(speed)

print("stop")

