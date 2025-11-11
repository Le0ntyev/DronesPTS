from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    drone.led_control(255, 0.0, 0.0, 0.0)
    time.sleep(3)
    drone.arm()
    time.sleep(3)
    drone.takeoff()
    time.sleep(3)
    drone.go_to_local_point(0.0, 1.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 1")
    drone.led_control(255, 1.0, 0.0, 0.0)
    time.sleep(0.2)
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.go_to_local_point(1.0, 1.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 2")
    drone.led_control(255, 1.0, 0.0, 0.0)
    time.sleep(0.2)
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.go_to_local_point(1.0, 0.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 3")
    drone.led_control(255, 1.0, 0.0, 0.0)
    time.sleep(0.2)
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.go_to_local_point(0.0, 0.0, 1.0, 0.0)
    while not drone.point_reached():
        pass
    print("Reached! 4")
    drone.led_control(255, 1.0, 0.0, 0.0)
    time.sleep(0.2)
    drone.led_control(255, 0.0, 0.0, 0.0)
finally:
    drone.land()

