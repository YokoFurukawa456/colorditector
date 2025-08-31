import cv2
import numpy as np
from PIL import Image
from utils import get_limits

blue=[255,0,0]
cap=cv2.VideoCapture(0)

#working with hsv color space not rgb

while True:
    ret, frame=cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    hsvImage=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerLimit, upperLimit=get_limits(color=blue)

    mask=cv2.inRange(hsvImage, lowerLimit, upperLimit)
    mask_=Image.fromarray(mask)

    bbox=mask_.getbbox()
    if bbox is not None:
        x1, y1, x2, y2=bbox
        frame=cv2.rectangle(frame, (x1,y1), (x2,y2), (0, 255,0), 5)
    print(bbox)

    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()