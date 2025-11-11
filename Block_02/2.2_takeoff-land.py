from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    drone.arm()
    time.sleep(5)
    drone.takeoff()
    time.sleep(5)
finally:
    drone.land()
