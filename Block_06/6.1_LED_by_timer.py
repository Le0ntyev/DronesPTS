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
        clr(1, 1, 1)
        time.sleep(0.1)
        clr(0, 0, 0)
        time.sleep(1)
finally:
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.land()
