from robotClasses import Motor

from time import sleep
import atexit

def straight(lm, rm, seconds):
    lm.runMotor(80)
    rm.runMotor(80)
    sleep(seconds)

def turn_left(lm, rm, seconds):
    lm.runMotor(5)
    rm.runMotor(80)
    sleep(seconds)

def turn_right(lm, rm, seconds):
    lm.runMotor(80)
    rm.runMotor(-80)
    sleep(seconds)

def spin_left(lm, rm, seconds):
    lm.runMotor(-80)
    rm.runMotor(80)
    sleep(seconds)

lm = Motor(1)
rm = Motor(2)

atexit.register(lm.turn_off_motor)
atexit.register(rm.turn_off_motor)


straight(lm,rm,1)
turn_right(lm,rm,4)
#straight(lm,rm,1)
#turn_left(lm,rm,2)
#straight(lm,rm,1)
#turn_left(lm,rm,2)
#straight(lm,rm,1)
#spin_left(lm,rm,2)
