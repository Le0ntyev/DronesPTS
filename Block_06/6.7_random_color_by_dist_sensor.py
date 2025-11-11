from pioneer_sdk import Pioneer
import time
import random

drone = Pioneer()
try:
    print(drone.get_battery_status(get_last_received=True))
    drone.arm()
    time.sleep(3)
    drone.takeoff()
    time.sleep(3)
    drone.go_to_local_point(0.0, 0.0, 1.0, 0.0)
    time.sleep(3)
    while True:
        a = drone.get_dist_sensor_data()
        if a != None:
            print(a, 0.0 < a < 0.5)
            if 0.0 < a < 0.5:
                drone.led_control(255, random.random(), random.random(), random.random())
finally:
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.land()
