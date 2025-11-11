import cv2
from pioneer_sdk import Pioneer
drone = Pioneer()
from pioneer_sdk import Camera
camera = Camera()
key = -1
screenshot_number = 1

try:
    while key != 113:
        frame = camera.get_cv_frame()
        if frame is not None:
            converted_frame = cv2.cvtColor(frame, 6)
            cv2.imshow("W", converted_frame)
            key = cv2.waitKey(1)
            if key == 32:
                cv2.imwrite("Screenshot" + str(screenshot_number) + ".png", frame)
                print("Screenshot" + str(screenshot_number) + ".png")
                screenshot_number += 1
            if key != -1:
                print(key)
finally:
    drone.land()
    cv2.destroyAllWindows()