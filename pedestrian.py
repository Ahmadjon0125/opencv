import cv2
import numpy as np

cv2.namedWindow('image')
cv2.createTrackbar('upper', 'image', 0, 255, lambda x :None)
img = cv2.imread("pedestrian_crossing.jpg")
# Draw a circle to the center of the image
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# cv2.imshow("image", img)
upper =0
lower=10

while True:
    cv2.imshow("image", img)
    # cv2.imshow("Gray", gray)
    upper = cv2.getTrackbarPos('upper', 'image')
    mask = cv2.inRange(gray, lower, upper )
    print(upper)
    k = cv2.waitKey(1)
    # if k==ord('+'):
    #     upper += 1
    # elif k==ord('-'):
    #     lower -= 1

    cv2.imshow("Mask", mask)
    # if k == 27:
    #     break


cv2.destroyAllWindows()