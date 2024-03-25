import subprocess, signal, sys

class RobotModes(object):
    mode_config = {
        "drive_forward": "straight_line_drive.py",
        "drive_backward": "drive_backward.py",
        "turn_right": "turn_right.py",
        "turn_left": "turn_left.py",
        "loop_drive": "drive_in_loop.py",
        "camera_sweep": "straight_line_sweep.py"
    }

    def __init__(self):
        self.current_process = None

    def is_running(self):
        return self.current_process and self.current_process.returncode is None
    
    def run(self, mode_name):
        while self.is_running():
            self.stop()
        script = self.mode_config[mode_name]
        self.current_process = subprocess.Popen(["python3", script])
    
    def stop(self):
        print("Stop being called")
        if self.is_running():
            self.current_process.send_signal(signal.SIGINT)
            self.current_process = None            

    menu_config = [
        {"mode_name": "drive_forward", "text": "Drive forward"},
        {"mode_name": "drive_backward", "text": "Drive backward"},
        {"mode_name": "turn_right", "text": "Turn right"},
        {"mode_name": "turn_left", "text": "Turn left"},
        {"mode_name": "loop_drive", "text": "Drive in a loop"},
        {"mode_name": "camera_sweep", "text": "Drive forward and scan environment"}
    ]