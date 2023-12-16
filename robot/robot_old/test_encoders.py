#!/usr/bin/python

from PCA9685 import PCA9685
import time
import logging
import math
from pid_controller import PIController
from gpiozero import DigitalInputDevice

ticks_per_revolution = 40.0
wheel_diameter_mm = 70.0

ticks_to_mm_const = (math.pi / ticks_per_revolution) * wheel_diameter_mm

Dir = [
    'forward',
    'backward',
]
pwm = PCA9685(0x40, debug=False)
pwm.setPWMFreq(50)

class MotorDriver():
    def __init__(self):
        self.PWMA = 0
        self.AIN1 = 1
        self.AIN2 = 2
        self.PWMB = 5
        self.BIN1 = 3
        self.BIN2 = 4

    def MotorRun(self, motor, index, speed):
        if speed > 100:
            return
        if(motor == 0):
            pwm.setDutycycle(self.PWMA, speed)
            if(index == Dir[0]):
                print ("1")
                pwm.setLevel(self.AIN1, 0)
                pwm.setLevel(self.AIN2, 1)
            else:
                print ("2")
                pwm.setLevel(self.AIN1, 1)
                pwm.setLevel(self.AIN2, 0)
        else:
            pwm.setDutycycle(self.PWMB, speed)
            if(index == Dir[0]):
                print ("3")
                pwm.setLevel(self.BIN1, 0)
                pwm.setLevel(self.BIN2, 1)
            else:
                print ("4")
                pwm.setLevel(self.BIN1, 1)
                pwm.setLevel(self.BIN2, 0)

    def MotorStop(self, motor):
        if (motor == 0):
            pwm.setDutycycle(self.PWMA, 0)
        else:
            pwm.setDutycycle(self.PWMB, 0)

class EncoderCounter(object):
	def __init__(self, pin_number):
		self.pulse_count = 0
		self.device = DigitalInputDevice(pin=pin_number)
		self.device.pin.when_changed = self.when_changed

	def when_changed(self, _, state):
		self.pulse_count += 1

def ticks_to_mm(ticks):
     return int(ticks_to_mm_const * ticks)

logger = logging.getLogger("straight-line ")
logging.basicConfig(level=logging.INFO)
logging.getLogger("pid_controller").setLevel(logging.DEBUG)


Motor = MotorDriver()

left_encoder = EncoderCounter(4)
right_encoder = EncoderCounter(26)
pid = PIController(proportional_constant=5, integral_constrant=0.3)

stop_at_time = time.time() + 8

speed = 50

Motor.MotorRun(0, 'forward', speed)
Motor.MotorRun(1, 'forward', speed)

while time.time() < stop_at_time:
    time.sleep(0.01)
    left = left_encoder.pulse_count
    right = right_encoder.pulse_count
    error = left - right
    adjustment = pid.get_value(error)
    right_speed = int(speed + adjustment)
    left_speed = int(speed - adjustment)
    logger.info(f"Left: {ticks_to_mm(left_encoder.pulse_count)} Right: {ticks_to_mm(right_encoder.pulse_count)}")
    #logger.debug(f"error: {error} adjustment: {adjustment:.2f}")
    #logger.info(f"left: {left} right: {right}, left_speed: {left_speed} right_speed: {right_speed}")
    Motor.MotorRun(0, 'forward', right_speed)
    Motor.MotorRun(1, 'forward', left_speed)

print("stop")
Motor.MotorStop(0)
Motor.MotorStop(1)
