from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    drone.arm()
    drone.takeoff()
    drone.go_to_local_point(0.0, 0.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 0")
    drone.go_to_local_point_body_fixed(0.0, 1.0, 0.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 1")
finally:
    drone.land()
