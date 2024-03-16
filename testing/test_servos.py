import sys
sys.path.insert(0, '/home/arahman/Documents/RobotCode')
from robotClasses import ServoMotor
from time import sleep


panServo = ServoMotor(0, 0x6f, 100, 1.51367, 1.09863)
tiltServo = ServoMotor(1, 0x6f, 100, 1.51367, 1.09863)

while True:
    position = int(input("Pan Position in degrees: "))
    #panServo.pwm.setPWM(0, 0, position)
    #tiltServo.pwm.setPWM(1, 0, position)
#panServo.circle_pan_tilt()
#tiltServo.circle_pan_tilt()
    panServo.rotate(position)
    position = int(input("Tilt Position in degrees: "))
    tiltServo.rotate(position)