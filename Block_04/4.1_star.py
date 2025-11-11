from pioneer_sdk import Pioneer
import time
import math
angle = math.pi * (108 / 180) # 108

drone = Pioneer() # 1,5708 3,14159 4,71239 6,28319
try:
    drone.arm()
    time.sleep(3)
    drone.takeoff()
    time.sleep(3)
    drone.go_to_local_point(0.0, 0.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("")
    print(" Reached! 0")
    for i in range(1, 6):
        drone.go_to_local_point_body_fixed(0.0, 1.0, 0.0, 0.0)
        while not drone.point_reached():
            pass
        print("")
        print(" Reached!", i)
        drone.go_to_local_point_body_fixed(0.0, 0.0, 0.0, angle)
        while not drone.point_reached():
            pass
        print("")
        print(" Reached!", i, "TURN")
finally:
    drone.land()
