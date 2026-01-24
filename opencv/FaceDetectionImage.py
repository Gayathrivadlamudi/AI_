import cv2
img=cv2.imread('h3.webp')
#we convert the image to gray so it will be easy to detect the images
grayImg=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#loding haarcascade modeule which is already present in cv2 whichhelps us to detects front faces for now
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml') #this xml file contains patterns of human face
#cv2.data.haarcascades is the path where the xml file is present it is in github folder https://github.com/opencv/opencv/tree/master/data/haarcascades
#cascadeclassifer loads the xml file so After loading the XML:face_cascade knows all the Haar features and stages
faces=face_cascade.detectMultiScale(grayImg,1.1,4)
#1.1 is scalefactor each time the algo runs it reduces the images size by 10 %
#4 is min neighborur how many rectangles around detected face required to consder a valid face
#suppose a face detected 5 times which is greater than minneigh so it is a face
#if it is 3 then it is not a face

#now faces will contain list of rectangles like faces=[(x1,y1,w1,h1),(x2,y2,w2,h2),.....]

#now we need to draw rectangles around faces
for (x,y,w,h) in faces:
    cv2.rectangle(grayImg,(x,y),(w+x,y+h),(0,255,0),2)
cv2.imshow('detectedFaces',grayImg)
cv2.waitKey(0)
cv2.destroyAllWindows()