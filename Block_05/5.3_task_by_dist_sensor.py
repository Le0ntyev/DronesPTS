from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    drone.arm()
    time.sleep(3)
    drone.takeoff()
    time.sleep(3)
    drone.go_to_local_point(0.0, 0.0, 1.5, 0.0)
    time.sleep(3)
    while True:
        a = drone.get_dist_sensor_data()
        if a != None:
            print(a, 0.0 < a < 1.0)
            if 0.0 < a < 1.0 and drone.point_reached():
                print("------------------ TASK ------------------")
                drone.go_to_local_point_body_fixed(1.0, 0.0, 0.0, 0.0)
finally:
    drone.land()
