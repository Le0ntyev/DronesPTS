import cv2
cap = cv2.VideoCapture(0)
key = -1
screenshot_number = 1
while key != 113:
    ret, frame = cap.read()
    cv2.imshow("W", frame)
    key = cv2.waitKey(1)
    if key == 32:
        cv2.imwrite("Screenshot" + str(screenshot_number) + ".png", frame)
        print("Screenshot" + str(screenshot_number) + ".png")
        screenshot_number += 1
cap.release()
cv2.destroyAllWindows()