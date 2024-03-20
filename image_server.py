from flask import Flask, render_template, Response
import camera_stream
import time

from robot_modes import RobotModes

app = Flask(__name__)

mode_manager = RobotModes()


# @app.route('/')
# def index():
#     return render_template('image_server.html')

def frame_generator():
    camera = camera_stream.setup_camera()
    time.sleep(0.1)
    for frame in camera_stream.start_stream(camera):
       encoded_bytes = camera_stream.get_encoded_bytes_for_frame(frame)
       yield (b'--frame\r\n'b'Content-Type: image/jpeg\r\n\r\n' + encoded_bytes + b'\r\n')

@app.route('/display')
def display():
    return Response(frame_generator(),mimetype='multipart/x-mixed-replace;boundary=frame')



@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = "no-cache, no-store, must-revalidate"
    return response

@app.route("/")
def index():
    return render_template('menu.html', menu=mode_manager.menu_config)

@app.route("/run/<mode_name>", methods=['POST'])
def run(mode_name):
    mode_manager.run(mode_name)
    return "%s running"

@app.route("/stop", methods=['POST'])
def stop():
    mode_manager.stop()
    return "stopped"

app.run(host="0.0.0.0", debug=True, port=5001)


