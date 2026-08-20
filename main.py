import cv2
import numpy as np
# Camera start
cap = cv2.VideoCapture(0)
while True:
    #Read camera frame
    ret, frame = cap.read()
    #Convert image to HSV
    hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    #Red color range
    lower_red = np.array([0, 120, 70])
    upper_red = np.array([10, 255, 255])
    #Green color range
    lower_green = np.array([40, 40, 40])
    upper_green = np.array([80, 255, 255]) 
    #Mask
    mask = cv2.inRange(hsv, lower_red, upper_red)
    green_mask = cv2.inRange(hsv, lower_green, upper_green)
    #Show Result
    result = cv2.bitwise_and(frame, frame, mask=mask)
    green_result = cv2.bitwise_and(frame, frame, mask=green_mask)
    #Show Outputs
    cv2.imshow("Original", frame)
    cv2.imshow("Mask", mask)
    cv2.imshow("Red Detection", result)
    cv2.imshow("Green Detection", green_result)
    # Show camera
    cv2.imshow("Camera", frame)
    #press q to exit
    if cv2.waitKey(1) == ord('q'):
        break
        #Close camera
        cap.release()
        cv2.destroyAllWindows()