import subprocess, signal

class RobotModes(object):
    mode_config = {
        "behavior_line": "straight_line_drive.py",
        "camera_sweep": "straight_line_sweep.py",
        "turn_right": "turn_right.py",
        "turn_left": "turn_left.py"
    }

    def __init__(self):
        self.current_process = None

    def is_running(self):
        return self.current_process and self.current_process is None
    
    def run(self, mode_name):
        while self.is_running():
            self.stop()
        script = self.mode_config[mode_name]
        self.current_process = subprocess.Popen(["python3", script])
    
    def stop(self):
        if self.is_running():
            self.current_process.send_signal(subprocess.signal.SIGINT)
            self.current_process = None
            

    menu_config = [
        {"mode_name": "behavior_line", "text": "Drive straight"},
        {"mode_name": "camera_sweep", "text": "Scan environment"},
        {"mode_name": "turn_right", "text": "Turn right"},
        {"mode_name": "turn_left", "text": "Turn left"}
    ]