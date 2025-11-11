from pioneer_sdk import Pioneer
import time
import random

drone = Pioneer()
try:
    while True:
        input()
        print(drone.get_battery_status(get_last_received=True))
        drone.led_control(255, random.random(), random.random(), random.random())
finally:
    drone.land()
