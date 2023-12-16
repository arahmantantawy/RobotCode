import robotClasses
import time

sensor_l = LeftUltrasonicSensor(17, 27)
while True:
    print(sensor_l.getDistance())
    time.sleep(0.1)