from Raspi_MotorHAT import Raspi_MotorHAT                   # Motor controller driver
from Raspi_MotorHAT.Raspi_PWM_Servo_Driver import PWM
from gpiozero import DigitalInputDevice, DistanceSensor     #DigitalInputDevice library for encoder sensor, and DistanceSensor library for Ultrasonic sensor
import atexit
import math
from time import sleep
from time import time
from threading import Thread
import time

#from robotClasses import *
#from gpiozero import DistanceSensor
#import time

#from robotClasses import Motor
#from robotClasses import ServoMotor
#from robotClasses import Wheel, FlyWheel, EncoderSensor

#from time import sleep
#import atexit
import logging
logger = logging.getLogger("Ojbect Distances")


# ----------------- Create robot car objects ----------------
# Create motors, wheels, and flywheels
# lb and rf motors are slower for the same speed given. For speed = 15, time = 1.35
# lb, rf motors turn 33 and 36 ticks, respectively, compared with 39 ticks for
# lf, rb motors
class Robot:
    def __init__(self, wheelRadius, interWheelDistance, flyWheelSlotNum, lfEncoderPin, lbEncoderPin, rfEncoderPin, rbEncoderPin, motorContI2CAddr, panServoCh, tiltServoCh, lSonicSenEcho, lSonicSenTrig, rSonicSenEcho, rSonicSenTrig):
        self.rfM = Motor(1)
        self.rbM = Motor(2)
        self.lfM = Motor(3)
        self.lbM = Motor(4)
        self.interWheelDistance = interWheelDistance
        self.lfWheel = Wheel(wheelRadius)
        self.lbWheel = Wheel(wheelRadius)
        self.rfWheel = Wheel(wheelRadius)
        self.rbWheel = Wheel(wheelRadius)
        self.lfFlyWheel = FlyWheel(flyWheelSlotNum)
        self.lbFlyWheel = FlyWheel(flyWheelSlotNum)
        self.rfFlyWheel = FlyWheel(flyWheelSlotNum)
        self.rbFlyWheel = FlyWheel(flyWheelSlotNum)
        self.lfEncoder = EncoderSensor(lfEncoderPin)
        self.lfEncoder.LinkFlyWheel(self.lfFlyWheel)
        self.lfEncoder.LinkWheel(self.lfWheel)
        self.lbEncoder = EncoderSensor(lbEncoderPin)
        self.lbEncoder.LinkFlyWheel(self.lbFlyWheel)
        self.lbEncoder.LinkWheel(self.lbWheel)
        self.rfEncoder = EncoderSensor(rfEncoderPin)
        self.rfEncoder.LinkWheel(self.rfWheel)
        self.rfEncoder.LinkFlyWheel(self.rfFlyWheel)
        self.rbEncoder = EncoderSensor(rbEncoderPin)
        self.rbEncoder.LinkWheel(self.rbWheel)
        self.rbEncoder.LinkFlyWheel(self.rbFlyWheel)
        self.panServo = ServoMotor(panServoCh, motorContI2CAddr, 100, 1.51367, 1.09863)
        self.tiltServo = ServoMotor(tiltServoCh, motorContI2CAddr, 100, 1.51367, 1.09863)
        self.sensor_l = DistanceSensor(echo=lSonicSenEcho, trigger=lSonicSenTrig, queue_len=2)
        self.sensor_r = DistanceSensor(echo=rSonicSenEcho, trigger=rSonicSenTrig, queue_len=2)
        atexit.register(self.stopAll)


    def straight(self, speed):
        self.lfM.runMotor(speed)
        self.lbM.runMotor(speed)
        self.rfM.runMotor(speed)
        self.rbM.runMotor(speed)

    def turnLeft(self, speed):
        self.lfM.runMotor(0.5 * speed)
        self.lbM.runMotor(0.5 * speed)
        self.rfM.runMotor(speed)
        self.rbM.runMotor(speed)

    
    def sharpLeft(self, speed, sleepTime):
        self.lfM.runMotor(0 * speed)
        self.lbM.runMotor(0 * speed)
        self.rfM.runMotor(speed)
        self.rbM.runMotor(speed)
        sleep(sleepTime)

    def turnRight(self, speed):
        self.lfM.runMotor(speed)
        self.lbM.runMotor(speed)
        self.rfM.runMotor(0.25 * speed)
        self.rbM.runMotor(0.25 * speed)

    def sharpRight(self, speed, sleepTime):
        self.lfM.runMotor(speed)
        self.lbM.runMotor(speed)
        self.rfM.runMotor(0 * speed)
        self.rbM.runMotor(0 * speed)
        sleep(sleepTime)

    def straightBackwards(self, speed):
        self.lfM.runMotor(-speed)
        self.lbM.runMotor(-speed)
        self.rfM.runMotor(-speed)
        self.rbM.runMotor(-speed)

    def getObjDistanceLeft(self):
        return self.sensor_l.distance * 100     # distance is returned in meters, converted to cm
    
    def getObjDistanceRight(self):
        return self.sensor_r.distance * 100
    
    def LogDistances(self):
        while True:
            logger.info(f"Left Distance: {self.getObjDistanceLeft():.2f}, Right Distance: {self.getObjDistanceRight():.2f}")
            sleep(0.2)

    def driveRobotPID(self, leftSpeed, rightSpeed, leftDistance, rightDistance):
        lfThread = Thread(target=self.lfM.runMotorPID, args=(self.lfEncoder, leftSpeed, leftDistance))
        lbThread = Thread(target=self.lbM.runMotorPID, args=(self.lbEncoder,leftSpeed, leftDistance))
        rfThread = Thread(target=self.rfM.runMotorPID, args=(self.rfEncoder, rightSpeed, rightDistance))
        rbThread = Thread(target=self.rbM.runMotorPID, args=(self.rbEncoder, rightSpeed, rightDistance))
        lfThread.start()
        lbThread.start()
        rfThread.start()
        rbThread.start()
        lfThread.join()
        lbThread.join()
        rfThread.join()
        rbThread.join()

    def turnRobotPID(self, angle, radius, time):
        leftDistance, rightDistance = self.TurnPID(angle, radius)
        print(leftDistance, rightDistance)
        leftSpeed = leftDistance/time
        rightSpeed = rightDistance/time
        print(leftSpeed, rightSpeed)
        self.driveRobotPID(leftSpeed, rightSpeed, leftDistance, rightDistance)
    
    def DriveDistance(self, leftDistance, rightDistance, pid, speed=50):
        if leftDistance <= rightDistance:
            shortDistance = leftDistance
            longDistance = rightDistance
            innerFMotor = self.lfM
            innerBMotor = self.lbM
            innerEncoder = self.lfEncoder
            outerFMotor = self.rfM
            outerBMotor = self.rbM
            outerEncoder = self.rfEncoder
        else:
            shortDistance = rightDistance
            longDistance = leftDistance
            innerFMotor = self.rfM
            innerBMotor = self.rbM
            innerEncoder = self.rfEncoder
            outerFMotor = self.lfM
            outerBMotor = self.lbM
            outerEncoder = self.lfEncoder
        speedRatio = (shortDistance / longDistance)
        innerSpeedSP = int(speedRatio * speed)
        innerSpeed = innerSpeedSP
        outerSpeedSP = speed
        outerSpeed = outerSpeedSP
        print(speedRatio)
        
        self.lfEncoder.reset()
        self.rfEncoder.reset()
        shortDistanceTraveled = 0
        longDistanceTraveled = 0
        innerFMotor.runMotor(innerSpeedSP)
        innerBMotor.runMotor(innerSpeedSP)
        outerFMotor.runMotor(outerSpeedSP)
        outerBMotor.runMotor(outerSpeedSP)
        #startTime = time.time()
        print(innerSpeedSP, outerSpeedSP)
        #print("Initial sleep...........")
        sleep(0.1)
        print("Starting control.........")
        while (shortDistanceTraveled < shortDistance) or (longDistanceTraveled < longDistance):
            sleep(0.01)
            shortDistanceTraveled = innerEncoder.getDistance() # get measurements first
            longDistanceTraveled = outerEncoder.getDistance()
            setPoint = speedRatio * longDistanceTraveled
            error = shortDistanceTraveled - setPoint
            adjustment = pid.Output(error)
            innerSpeed = max(int(innerSpeedSP - adjustment), 0) # use innerSpeed
            outerSpeed = max(int(outerSpeedSP + adjustment), 0)
            innerFMotor.runMotor(innerSpeed)
            innerBMotor.runMotor(innerSpeed)        
            outerFMotor.runMotor(outerSpeed)
            outerBMotor.runMotor(outerSpeed)
            logger.info(f"SP: {setPoint:.2f}, shortDistTrav: {shortDistanceTraveled:.2f}, Error: {error:.2f}, longDistTrav: {longDistanceTraveled:.2f}, InSpeed: {innerSpeed:.2f}, OutSpeed: {outerSpeed:.2f}")
            #print(setPoint, shortDistanceTraveled, error, adjustment, longDistanceTraveled, innerSpeed, outerSpeed)

            # .............Speed Control ...............
            # timeDiff = time.time() - startTime
            # innerSpeed = shortDistanceTraveled/timeDiff
            # innerError = innerSpeed - innerSpeedSP
            # adjustment = pid.Output(innerError)
            # innerSpeed = int(innerSpeedSP - adjustment)
            # innerFMotor.runMotor(innerSpeed)
            # innerBMotor.runMotor(innerSpeed)
            # outerSpeed = longDistanceTraveled/timeDiff
            # outerError = outerSpeed - outerSpeedSP
            # adjustment = pid.Output(outerError)
            # outerSpeed = int(outerSpeedSP - adjustment)
            # outerFMotor.runMotor(outerSpeed)
            # outerBMotor.runMotor(outerSpeed)
            # print(innerError, innerSpeed, outerError, outerSpeed, shortDistanceTraveled, longDistanceTraveled)
            
            
            # if leftDistance <= rightDistance:
            #     setPoint = speedRatio * rightDistanceTraveled 
            #     error = leftDistanceTraveled - setPoint
            #     adjustment = pid.Output(error)
            #     leftSpeed = int(leftSpeedSP- adjustment)
            #     self.lM.runMotor(leftSpeed)
            # else:
            #     setPoint = speedRatio * leftDistanceTraveled
            #     error = rightDistanceTraveled - setPoint
            #     adjustment = pid.Output(error)
            #     rightSpeed = int(rightSpeedSP - adjustment)
            #     self.rM.runMotor(rightSpeed)
            # leftDistanceTraveled = self.lEncoder.getDistance()
            # rightDistanceTraveled = self.rEncoder.getDistance()
            #logger.info(f"Distance travelled: {distanceTravelled:.2f}")


    def Turn(self, angle, radius, pid, speed=80):
        shortDistance = (radius - (self.interWheelDistance/2)) * math.radians(angle)
        print(math.radians(angle))
        longDistance = (radius + (self.interWheelDistance/2)) * math.radians(angle)
        if angle < 0:       # left turn
            leftDistance = shortDistance
            rightDistance = longDistance
        else:
            leftDistance = longDistance
            rightDistance = shortDistance
        print(leftDistance, rightDistance)
        self.DriveDistance(leftDistance, rightDistance, pid, speed)

    def TurnPID(self, angle, radius):
        shortDistance = (radius - (self.interWheelDistance/2)) * math.radians(abs(angle))
        print(math.radians(angle))
        longDistance = (radius + (self.interWheelDistance/2)) * math.radians(abs(angle))
        if angle < 0:       # left turn
            leftDistance = shortDistance
            rightDistance = longDistance
        else:
            leftDistance = longDistance
            rightDistance = shortDistance
        return leftDistance, rightDistance
        
        

    def sweepPan(self, time):
        resolution = 0.01
        increment = 360*resolution/time
        angle = 0
        totalAngle = 0
        self.panServo.rotate(angle)
        while math.ceil(totalAngle) != 360:
            if (math.ceil(angle) == 90) or (math.floor(angle) == -90):
                increment = - increment
            angle += increment
            print(angle)
            sleep(resolution)
            self.panServo.rotate(angle)
            totalAngle += abs(increment)

    def sweepTilt(self, time):
        resolution = 0.01
        increment = 360*resolution/time
        angle = 0
        totalAngle = 0
        self.tiltServo.rotate(angle)
        while math.ceil(totalAngle) != 360:
            if (math.ceil(angle) == 90) or (math.floor(angle) == -90):
                increment = - increment
            angle += increment
            print(angle)
            sleep(resolution)
            self.tiltServo.rotate(angle)
            totalAngle += abs(increment)

    def stopAll(self):
        self.lfM.turn_off_motor()
        self.lbM.turn_off_motor()
        self.rfM.turn_off_motor()
        self.rbM.turn_off_motor()
        self.panServo.stop_all()
        self.lfEncoder.stop()
        self.lbEncoder.stop()
        self.rfEncoder.stop()
        self.rbEncoder.stop()
    

class Motor:
    def __init__(self, motorChNum):
        self.mh = Raspi_MotorHAT(addr=0x6f)
        self.motor = self.mh.getMotor(motorChNum)
        self.pid = PIDController(0.1, 0.1, 0)

    def runMotor(self, speed):        
        self.motor.setSpeed(int(abs(speed)*255/100))  # speed from -100 to 100 (negative for backward)
        if speed > 0:
            self.motor.run(Raspi_MotorHAT.FORWARD)
        else:
            self.motor.run(Raspi_MotorHAT.BACKWARD)

    def turn_off_motor(self):
        self.motor.run(Raspi_MotorHAT.RELEASE)

    def runMotorPID(self, encoder, speed, distance):
        # speed given in cm/sec. Convert to ticks/sec for control purposes
        # To set PWM, 30 ticks/ sec is approximately setspeed = 15
        speedTicks = (speed/13.5)*40        # speed in ticks/sec
        rawSpeed = (speedTicks/30)*15       # speed from -100 to 100
        #print(rawSpeed)
        self.runMotor(rawSpeed)
        distanceTraveled = 0
        dt = 0
        startTime = time.time()
        sleep(0.5)
        while distanceTraveled < distance:
            distanceTraveled = encoder.getDistance()
            dt = time.time() - startTime
            actualSpeed = distanceTraveled/dt
            error = actualSpeed - rawSpeed
            adjustment = self.pid.Output(error)
            #print(distanceTraveled, rawSpeed, actualSpeed, error, adjustment)
            newSpeed = rawSpeed - adjustment
            self.runMotor(newSpeed)
            #print(newSpeed)
            sleep(0.1)


        

class PIDController:
    def __init__(self, P, I, D):
        self.P = P
        self.I = I
        self.D = D
        self.integralSum = 0

    def Output(self, error):
        PropTerm = self.P * error
        self.integralSum += error
        IntegTerm = self.I * self.integralSum
        # derivative term
        DerivTerm = 0
        return PropTerm + IntegTerm + DerivTerm
    
    def Reset(self):
        self.integralSum = 0

class ServoMotor:
    def __init__(self, chNum, I2CAddress=0x6f, pwmfreq=100, midpoint=1.51367, deflect90=1.09863):
        self.pwm = PWM(I2CAddress)
        self._channels = [0, 1, 14, 15]
        self.chNum = chNum
        self.pwmFreq = pwmfreq
        self.pwm.setPWMFreq(pwmfreq)
        self.servo_mid_point_ms = midpoint      # 1.51367
        self.deflect_90_in_ms = deflect90       # 1.09863 
        period_in_ms = 1000/self.pwmFreq
        pulse_steps = 4096
        steps_per_ms = pulse_steps/period_in_ms # 409.6
        self.steps_per_degree = (self.deflect_90_in_ms * steps_per_ms)/90   # 5
        self.servo_mid_point_steps = self.servo_mid_point_ms * steps_per_ms # 620
        atexit.register(self.stop_all)
  

    def _convert_degrees_to_steps(self, position):
        return int(self.servo_mid_point_steps + (position * self.steps_per_degree))
    
    def rotate(self, angle):
        if angle > 90 or angle < -90:
            raise ValueError("Angle outside of range")
        end_step = self._convert_degrees_to_steps(angle)
        self.pwm.setPWM(self.chNum,0,end_step)

    def stop_all(self):
        off_bit = 4096
        self.pwm.setPWM(self._channels[0], 0, off_bit)
        self.pwm.setPWM(self._channels[1], 0, off_bit)
        self.pwm.setPWM(self._channels[2], 0, off_bit)
        self.pwm.setPWM(self._channels[3], 0, off_bit)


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
        self.direction = 1
        self.device = DigitalInputDevice(pin=pin_number)
        self.device.pin.when_changed = self.when_changed        # when_changed is called every time the pin changes (pulse is received)

    def when_changed(self, _, state):                           # not sure what state is, function definition is as per hardware manufacturer code
        self.pulse_count += self.direction

    def LinkFlyWheel(self, flywheelObj):
        self.flywheel = flywheelObj

    def LinkWheel(self, wheelObj):
        self.wheel = wheelObj

    def setDirection(self, direction):
        assert abs(direction) == 1
        self.direction = direction
    
    def getDistance(self):
        return (self.pulse_count* 2 * math.pi * self.wheel.getRadius()/(2*self.flywheel.getNumSlots()))
    
    def reset(self):
        self.pulse_count = 0

    def stop(self):
        self.device.close()

    



# class Camera:

# class PanServo:

# class TiltServo:
