from pioneer_sdk import Pioneer
import time

drone = Pioneer()

current_color = [0, 0, 0]
def clr(r, g, b):
    global current_color
    if [r, g, b] != current_color:
        drone.led_control(255, r, g, b)
        current_color = [r, g, b]

try:
    print(drone.get_battery_status(get_last_received=True))
    while True:
        a = drone.get_dist_sensor_data(get_last_received=True)
        if a != None:
            if 0.0 < a < 0.5:
                clr(1, 0, 0)
            elif 0.5 < a < 1.0:
                clr(1, 1, 0)
            elif 1.0 < a:
                clr(0, 1, 0)
finally:
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.land()
