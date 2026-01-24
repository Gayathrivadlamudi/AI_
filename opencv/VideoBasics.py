import cv2
videoCap=cv2.VideoCapture(0) #this open our default laptop webcam
while True:
    ret,frame=videoCap.read()
    print(ret)
    if not ret:
        print(ret)
        break
    grayImg=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    cv2.imshow('grayimages',grayImg)
    if cv2.waitKey(1)&0xFF ==ord('q'): #here waitkey(1) it wait 1 milliseconds for entering the key if not it will retunr -1 and persom bitwise opention to get last 8 bits and ord('q') means it gives the ascii value
        break
videoCap.release()#frees the camera
cv2.destroyAllWindows()
