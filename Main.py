import cv2 

import numpy as np # numerical library for handling the image

cap = cv2.VideoCapture(1)
background = cv2.imread("./Image.jpg") # reading the background image

while cap.isOpened():
    #capture the live frame
    ret, current_frame = cap.read()
    if ret:
        #converting the color from BGR to HSV
        hsv_frame = cv2.cvtColor(current_frame, cv2.COLOR_BGR2HSV)

        #generating mask to detect red color
        lower_red = np.array([0, 120, 70])
        upper_red = np.array([10, 255, 255])
        mask1 = cv2.inRange(hsv_frame, lower_red, upper_red)

        lower_red = np.array([170, 120, 70])
        upper_red = np.array([180, 255, 255])
        mask2 = cv2.inRange(hsv_frame   , lower_red, upper_red)

        #combining the masks to detect red color
        red_mask  = mask1 + mask2

        red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=10)
        red_mask = cv2.dilate(red_mask, np.ones((3, 3), np.uint8), iterations=1)

        #substituting the red mask with the background image
        part1 = cv2.bitwise_and(background, background, mask=red_mask)
        

        #detecting the things that are not red in color
        red_free = cv2.bitwise_not(red_mask)

        #if cloak is not present show the curent image 
        part2 = cv2.bitwise_and(current_frame, current_frame, mask=red_free)


        #final output 
        final_output = cv2.addWeighted(part1, 1, part2, 1, 0)

        cv2.imshow("red mask", final_output)

        if cv2.waitKey(5) == ord('q'):
            break
            
cap.release()
cv2.destroyAllWindows()
        