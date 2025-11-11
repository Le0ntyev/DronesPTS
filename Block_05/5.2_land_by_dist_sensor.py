from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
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
                print("LANDING")
                drone.land()
                time.sleep(3)
                exit
finally:
    drone.land()
