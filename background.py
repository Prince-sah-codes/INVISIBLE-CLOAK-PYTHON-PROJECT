import cv2
#creating a videocapture object 

cap = cv2.VideoCapture(1)

while cap.isOpened():
    ret, background = cap.read()

    if ret:
        cv2.imshow("Image", background)
        if cv2.waitKey(5) == ord('q'):
            #save the background image
            cv2.imwrite("Image.jpg", background)
            break

cap.release()
cv2.destroyAllWindows()