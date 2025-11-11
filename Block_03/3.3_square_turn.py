from pioneer_sdk import Pioneer
import time
import math
pi = math.pi
drone = Pioneer() # 1,5708 3,14159 4,71239 6,28319
try:
    drone.arm()
    time.sleep(5)
    drone.takeoff()
    time.sleep(5)
    drone.go_to_local_point(0.0, 0.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 0")
    drone.go_to_local_point(0.0, 1.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 1")
    drone.go_to_local_point_body_fixed(0.0, 0.0, 0.0, 1.5708)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 1 TURN")
    drone.go_to_local_point(1.0, 1.0, 1.0, 1.5708)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 2")
    drone.go_to_local_point_body_fixed(0.0, 0.0, 0.0, 1.5708)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 2 TURN")
    drone.go_to_local_point(1.0, 0.0, 1.0, 3.14159)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 3")
    drone.go_to_local_point_body_fixed(0.0, 0.0, 0.0, 1.5708)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 3 TURN")
    drone.go_to_local_point(0.0, 0.0, 1.0, 6.28319)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 4")
finally:
    drone.land()
