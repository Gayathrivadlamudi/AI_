import cv2
face_cascades=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
videoCapture=cv2.VideoCapture(0)
name=input("Enter name to display or EXIT")
while True:
    ret,frame=videoCapture.read()
    grayImage=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    if name=="EXIT":
        break
    if not ret:
        print('failed')
        break
    faces=face_cascades.detectMultiScale(grayImage,1.1,4)
    for (x,y,w,h) in faces:
        cv2.rectangle(grayImage,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(grayImage,name,(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.9,(0,255,0),2)
        croped_img=grayImage[y:y+h,x:x+w]
    cv2.imshow('orginal',grayImage)
    if cv2.waitKey(1)&0xFF ==ord('q'): #here waitkey(1) it wait 1 milliseconds for entering the key if not it will retunr -1 and persom bitwise opention to get last 8 bits and ord('q') means it gives the ascii value
        break
cv2.imshow('croped img',croped_img)
cv2.waitKey(0)
videoCapture.release()
cv2.destroyAllWindows()
