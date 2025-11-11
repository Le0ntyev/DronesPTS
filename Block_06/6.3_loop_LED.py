from pioneer_sdk import Pioneer
import time

drone = Pioneer()

try:
    print(drone.get_battery_status(get_last_received=True))
    while True:
        drone.led_control(0, 1.0, 1.0, 1.0)
        time.sleep(0.1)
        drone.led_control(0, 0.0, 0.0, 0.0)
        time.sleep(0.1)
        drone.led_control(1, 1.0, 1.0, 1.0)
        time.sleep(0.1)
        drone.led_control(1, 0.0, 0.0, 0.0)
        time.sleep(0.1)
        drone.led_control(2, 1.0, 1.0, 1.0)
        time.sleep(0.1)
        drone.led_control(2, 0.0, 0.0, 0.0)
        time.sleep(0.1)
        drone.led_control(3, 1.0, 1.0, 1.0)
        time.sleep(0.1)
        drone.led_control(3, 0.0, 0.0, 0.0)
        time.sleep(0.1)
finally:
    drone.led_control(255, 0.0, 0.0, 0.0)
    drone.land()
