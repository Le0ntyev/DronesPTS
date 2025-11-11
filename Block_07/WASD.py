import cv2
from pioneer_sdk import Pioneer
drone = Pioneer()
from pioneer_sdk import Camera
camera = Camera()
key = -1
screenshot_number = 1

try:
    drone.arm()
    drone.takeoff()
    drone.go_to_local_point_body_fixed(0, 0, 1, 0)
    while key != 27:
        frame = camera.get_cv_frame()
        if frame is not None:
            cv2.imshow("W", frame)
            key = cv2.waitKey(1)
            if key == 32:
                cv2.imwrite("Screenshot" + str(screenshot_number) + ".png", frame)
                print("Screenshot" + str(screenshot_number) + ".png")
                screenshot_number += 1
            if key != -1:
                print(key)
            if key == 113 and drone.point_reached():
                drone.go_to_local_point_body_fixed(0, 0, 0.5, 0)
            if key == 101 and drone.point_reached():
                drone.go_to_local_point_body_fixed(0, 0, -0.5, 0)
            if key == ord("w") and drone.point_reached():
                drone.go_to_local_point_body_fixed(0, 0.5, 0, 0)
            if key == ord("a") and drone.point_reached():
                drone.go_to_local_point_body_fixed(-0.5, 0, 0, 0)
            if key == ord("s") and drone.point_reached():
                drone.go_to_local_point_body_fixed(0, -0.5, 0, 0)
            if key == ord("d") and drone.point_reached():
                drone.go_to_local_point_body_fixed(0.5, 0, 0, 0)
            
finally:
    drone.land()
    cv2.destroyAllWindows()