import cv2
import pandas as pd
from datetime import datetime
attendence_data=[]
#load the face detector
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
#start the webcam
videoCapture=cv2.VideoCapture(0)
while True:
    name=input("Enter your name to get the attendence or Type Exit")
    if name=='Exit':
        break
    detected=False
    while True:
        ret,frame=videoCapture.read() #webcam taking a mini photo every fraction of a second.
        if not ret:
            break
            #we need to change the frame into gray color
        grayImage=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
            #there may be multiple images so we need to get all those images
        faces=face_cascade.detectMultiScale(grayImage,1.1,5)
        for (x,y,w,h) in faces:
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
            if not detected:
                timestamp=datetime.now().strftime("%y-%m-%d %H-%M-%S")
                filename=f"Attendance_photos/{name}_{timestamp}.png"
                cv2.imwrite(filename,frame)
                attendence_data.append([name,timestamp])
                detected=True
                cv2.imshow('deteceted',frame)
                print("press c to contineu")
                while True:
                    key =cv2.waitKey(1)&0xFF
                    if key==ord('c'):
                        cv2.destroyWindow('deteceted')
                        print('destroyed')
                        break
        cv2.waitKey(0)
        break
    df=pd.DataFrame(attendence_data,columns=['Name','Date'])
    df.to_csv('attendence.csv',mode='a',index=False,header=False)
videoCapture.release()
cv2.destroyAllWindows()

