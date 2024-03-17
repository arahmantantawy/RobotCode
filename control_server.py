from flask import Flask, render_template
from robot_modes import RobotModes

app = Flask(__name__)
mode_manager = RobotModes()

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

app.run(host="0.0.0.0", debug=True)