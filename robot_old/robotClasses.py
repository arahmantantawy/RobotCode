from PCA9685 import PCA9685
from gpiozero import DigitalInputDevice, DistanceSensor     #DigitalInputDevice library for encoder sensor, and DistanceSensor library for Ultrasonic sensor
import math


pwm = PCA9685(0x40, debug=False)
pwm.setPWMFreq(50)

# In next iteration, I will create a single class to represent both left and right motors
class EngineLeft:
    def __init__(self):
        self.PWMA = 0           # defines motor connections to the motor controller
        self.AIN1 = 1
        self.AIN2 = 2

    def MotorRun(self, direction, speed):
        if speed > 100:
            return
        pwm.setDutycycle(self.PWMA, speed)
        if(direction == 'fwd'):
            print ("Left Motor Moving forward")
            pwm.setLevel(self.AIN1, 0)
            pwm.setLevel(self.AIN2, 1)
        else:
            print ("Left Motor Moving backward")
            pwm.setLevel(self.AIN1, 1)
            pwm.setLevel(self.AIN2, 0)

    def MotorStop(self):
        pwm.setDutycycle(self.PWMA, 0)        

class EngineRight:
    def __init__(self):
        self.PWMB = 5
        self.BIN1 = 3
        self.BIN2 = 4

    def MotorRun(self, direction, speed):
        if speed > 100:
            return
        pwm.setDutycycle(self.PWMB, speed)
        if(direction == 'fwd'):
            print ("Right Motor Moving forward")
            pwm.setLevel(self.BIN1, 0)
            pwm.setLevel(self.BIN2, 1)
        else:
            print ("Right Motor Moving backward")
            pwm.setLevel(self.BIN1, 1)
            pwm.setLevel(self.BIN2, 0)

    def MotorStop(self):
        pwm.setDutycycle(self.PWMB, 0)


class FlyWheel:
    def __init__(self, NumSlots):
        self.NumSlots = NumSlots

    def getNumSlots(self):
        return self.NumSlots

class Wheel:
    def __init__(self, radius):
        self.radius = radius

    def getRadius(self):
        return self.radius
        

class EncoderSensor:
    def __init__(self, pin_number):
        self.pulse_count = 0
        self.device = DigitalInputDevice(pin=pin_number)
        self.device.pin.when_changed = self.when_changed        # when_changed is called every time the pin changes (pulse is received)

    def when_changed(self, _, state):                           # not sure what state is, function definition is as per hardware manufacturer code
        self.pulse_count += 1


    def LinkFlyWheel(self, flywheelObj):
        self.flywheel = flywheelObj

    def LinkWheel(self, wheelObj):
        self.wheel = wheelObj

    
    def getDistance(self):
        return (self.pulse_count* 2 * math.pi * self.wheel.getRadius()/self.flywheel.getNumSlots())
    
    def reset(self):
        self.pulse_count = 0

class LeftUltrasonicSensor:
    def __init__(self, echo_pin, trigger_pin):
        self.sensor = DistanceSensor(echo=echo_pin, trigger=trigger_pin, queue_len=2)

    def getDistance(self):
        return (self.sensor.distance * 100)     # Distance is returned in meters so I convert it to cm



# class Camera:

# class PanServo:

# class TiltServo: