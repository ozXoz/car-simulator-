def update_physics(car):
    # ENGINE OFF
    if not car.engine_on:
        car.rpm = max(car.rpm - 200, 0)
        car.speed = max(car.speed - 3, 0)
        return

    idle_rpm = 800
    max_rpm = 6500

    # ---------- THROTTLE → RPM ----------
    target_rpm = idle_rpm + car.throttle * (max_rpm - idle_rpm)

    if car.gear == "S":
        target_rpm += 500

    if car.rpm < target_rpm:
        car.rpm += 120
    elif car.rpm > target_rpm:
        car.rpm -= 180

    car.rpm = min(max_rpm, max(idle_rpm, car.rpm))

    # ---------- ACCELERATION ----------
    accel = car.throttle * 1.5

    if car.gear == "D":
        car.speed += accel
    elif car.gear == "R":
        car.speed -= accel
    elif car.gear == "S":
        car.speed += accel * 2.0
    else:
        car.speed *= 0.98

    # ---------- BRAKING ----------
    if car.brake > 0:
        brake_force = car.brake * 1.2

        if car.speed > 0:
            car.speed -= brake_force
        elif car.speed < 0:
            car.speed += brake_force

        car.rpm -= car.brake * 300

    # ---------- ROLLING RESISTANCE ----------
    if car.throttle < 0.05 and car.brake < 0.05:
        car.speed *= 0.995

    # ---------- AUTOMATIC TRANSMISSION ----------
    car.shift_event = False

    if car.gear in ["D", "S"]:

        # SHIFT UP
        if car.rpm > 4000 and car.gear_number < 6:
            car.gear_number += 1
            car.rpm -= 1800
            car.shift_event = True

        # SHIFT DOWN
        if car.rpm < 1800 and car.gear_number > 1:
            car.gear_number -= 1
            car.rpm += 1200
            car.shift_event = True

    elif car.gear == "R":
        car.gear_number = -1

    elif car.gear in ["P", "N"]:
        car.gear_number = 0

    # ---------- RPM BASED ON SPEED ----------
    if abs(car.speed) > 1:
        ratio = {
            1: 65,
            2: 50,
            3: 38,
            4: 28,
            5: 22,
            6: 18
        }.get(car.gear_number, 45)

        car.rpm = max(
            900,
            min(
                6500,
                800 + abs(car.speed) * ratio
            )
        )

    # ---------- LIMITS ----------
    car.speed = max(-40, min(220, car.speed))

 
    # ---------- TEMPS / LEVELS SIM ----------
    if car.engine_on:
        target = 95 + (car.throttle * 15)
        car.engine_temp += (target - car.engine_temp) * 0.02
    else:
        car.engine_temp += (60 - car.engine_temp) * 0.02

    car.coolant_level = max(0.0, min(1.0, car.coolant_level))
    car.oil_level = max(0.0, min(1.0, car.oil_level))

    car.update_startup_blink()

