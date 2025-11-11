from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    #drone.arm()
    #drone.takeoff()
    #time.sleep(5)
    while True:
        a = drone.get_dist_sensor_data()
        if not a == None:
            print(a)
finally:
    drone.land()
