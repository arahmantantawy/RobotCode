#from picamera.array import PiRGBArray
#from picamera import PiCamera
from picamera2 import Picamera2
import numpy as np
import cv2
import time
from picamera2.encoders import JpegEncoder
from picamera2.outputs import FileOutput
from threading import Condition
import io



size = (640, 480)
encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), 90]

def setup_camera():
    camera = Picamera2()
    camera.resolution = size
    #camera.framerate = 30
    camera.rotation = 180
    return camera


def start_stream(camera):
    camera.start()
    time.sleep(1)
    #image_storage = PiRGBArray(camera, size=size)
    image_storage = np.empty((480, 640, 3), dtype=np.uint8)
    while True:
        image_storage = camera.capture_array("main")
        image_axis0flip = np.flip(image_storage, axis=0)
        image_rotated = np.flip(image_axis0flip, axis=1)
        yield image_rotated
    

    # cam_stream = camera.capture_continuous(image_storage, format="bgr", use_video_port=True)
    # for raw_frame in cam_stream:
    #    yield raw_frame.array
    #    image_storage.truncate(0)

def get_encoded_bytes_for_frame(frame):
    result, encoded_image = cv2.imencode('.jpg', frame, encode_param)
    return encoded_image.tostring()