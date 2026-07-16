import cv2 
import numpy as np

#Read the video from file
cap = cv2.VideoCapture("video.mp4")
# ret, frame  = cap.read()
# print(ret)
# print(frame.shape)
# cv2.imshow("Image", frame)
# cv2.waitKey(0)


while True:
    ret, frame =  cap.read()
    if not ret:
        break

    cv2.imshow('frame', frame)
    if cv2.waitKey(1) == 27:
        break
        
cap.release()
cv2.destroyAllWindows()


