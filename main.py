import cv2
import numpy as np

print("OpenCV version:", cv2.__version__)

img = np.zeros((512, 512,3), np.uint8)
# Draw a circle to the center of the image
cv2.circle(img, (256, 256), 100, (0, 0, 255),2),
cv2.imshow("Image", img)
# wait for any key press
cv2.waitKey(0)
# close all open windows
cv2.destroyAllWindows()
