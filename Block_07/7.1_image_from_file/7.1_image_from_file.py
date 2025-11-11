import cv2
image = cv2.imread("image.png")
while cv2.waitKey(0) != 113:
    cv2.imshow("W", image)
