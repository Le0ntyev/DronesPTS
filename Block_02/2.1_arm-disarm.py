from pioneer_sdk import Pioneer
import time

drone = Pioneer()
try:
    drone.arm()
    time.sleep(5)
    drone.disarm()
    #drone.get_battery_status(get_last_received=True)
    #drone.takeoff()
finally:
    drone.land()
