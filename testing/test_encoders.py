#!/usr/bin/python

import logging
import time

#from pid_controller import PIController
from robotClasses import *



lM = Motor(1)
rM = Motor(2)
lWheel = Wheel(5)
rWheel = Wheel(5)
lFlyWheel = FlyWheel(20)
rFlyWheel = FlyWheel(20)
lEncoder = EncoderSensor(4)
lEncoder.LinkFlyWheel(lFlyWheel)
lEncoder.LinkWheel(lWheel)
rEncoder = EncoderSensor(26)
rEncoder.LinkWheel(rWheel)
rEncoder.LinkFlyWheel(rFlyWheel)


logger = logging.getLogger("straight-line ")
logging.basicConfig(level=logging.INFO)
logging.getLogger("pid_controller").setLevel(logging.DEBUG)




# pid = PIController(proportional_constant=5, integral_constrant=0.3)

stop_at_time = time.time() + 8

speed = 50

atexit.register(lM.turn_off_motor)
atexit.register(rM.turn_off_motor)

while time.time() < stop_at_time:
    time.sleep(0.01)
    left = lEncoder.pulse_count
    print(left)
    right = rEncoder.pulse_count
    print(right)
    #error = left - right
    #adjustment = pid.get_value(error)
    #right_speed = int(speed + adjustment)
    #left_speed = int(speed - adjustment)
    logger.info(f"Left: {lEncoder.getDistance()} Right: {rEncoder.getDistance()}")
    #logger.debug(f"error: {error} adjustment: {adjustment:.2f}")
    #logger.info(f"left: {left} right: {right}, left_speed: {left_speed} right_speed: {right_speed}")
    lM.runMotor(speed)
    rM.runMotor(speed)

print("stop")

