import time


class CarState:
    def __init__(self):
        # Engine
        self.engine_on = False
        self.engine_start_time = None

        # Motion
        self.rpm = 0
        self.speed = 0

        # Transmission
        self.gear = "P"        # P R N D S
        self.gear_number = 0   # 1–6 for D mode, -1 for R
        self.shift_event = False

        # Pedals
        self.throttle = 0.0
        self.brake = 0.0

        # Lights & signals
        self.brake_lights = False
        self.turn_left = False
        self.turn_right = False
        self.check_engine = False
        self.blind_spot_left = False
        self.blind_spot_right = False

        # Startup
        self.startup_blink = False

        # Temps / levels
        self.engine_temp = 90
        self.coolant_level = 1.0
        self.oil_level = 1.0
        self.outside_temp = 10.5


    # ---------- ENGINE ----------
    def start_engine(self):
        self.engine_on = True
        self.engine_start_time = time.time()
        self.startup_blink = True

    def stop_engine(self):
        self.engine_on = False
        self.engine_start_time = None
        self.rpm = 0
        self.speed = 0
        self.throttle = 0.0
        self.brake = 0.0
        self.brake_lights = False
        self.gear = "P"
        self.gear_number = 0
        self.shift_event = False
        self.startup_blink = False

    # ---------- CONTROLS ----------
    def set_gear(self, gear):
        if gear in ["P", "R", "N", "D", "S"]:
            self.gear = gear

            # Reset gear numbers when mode changes
            if gear in ["P", "N"]:
                self.gear_number = 0
            elif gear == "R":
                self.gear_number = -1
            elif gear in ["D", "S"]:
                self.gear_number = 1

    def set_throttle(self, value):
        self.throttle = max(0.0, min(1.0, value))

    def set_brake(self, value):
        self.brake = max(0.0, min(1.0, value))
        self.brake_lights = self.brake > 0.05

    # ---------- STARTUP ----------
    def update_startup_blink(self):
        if self.engine_start_time and time.time() - self.engine_start_time > 1:
            self.startup_blink = False

    # ---------- EXPORT ----------
    def to_dict(self):
        return {
            "engine_on": self.engine_on,
            "rpm": int(self.rpm),
            "speed": round(self.speed, 1),
            "gear": self.gear,
            "gear_number": self.gear_number,
            "shift_event": self.shift_event,
            "throttle": self.throttle,
            "brake": self.brake,
            "brake_lights": self.brake_lights,
            "turn_left": self.turn_left,
            "turn_right": self.turn_right,
            "check_engine": self.check_engine,
            "blind_spot_left": self.blind_spot_left,
            "blind_spot_right": self.blind_spot_right,
            "startup_blink": self.startup_blink,
            "engine_temp": round(self.engine_temp, 1),
"coolant_level": round(self.coolant_level, 2),
"oil_level": round(self.oil_level, 2),
"outside_temp": round(self.outside_temp, 1),
        }
