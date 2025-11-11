from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    drone.arm()
    time.sleep(5)
    drone.takeoff()
    time.sleep(5)
    drone.go_to_local_point(0.0, 0.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 0")
    drone.go_to_local_point_body_fixed(0.0, 1.0, 0.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 1")
    drone.go_to_local_point_body_fixed(1.0, 0.0, 0.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 2")
    drone.go_to_local_point_body_fixed(0.0, -1.0, 0.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 3")
    drone.go_to_local_point_body_fixed(-1.0, 0.0, 0.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 4")
finally:
    drone.land()
