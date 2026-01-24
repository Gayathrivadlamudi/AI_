import cv2
videoCapture=cv2.VideoCapture(0)
while True:
    ret,frame=videoCapture.read()
    #convert the image to gray
    grayImg=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    #apply blur so it reduces the noise
    blurImg=cv2.GaussianBlur(grayImg,(7,7),0)
    #apply threshold
    # _,thresImg=cv2.threshold(grayImg,150,255,cv2.THRESH_BINARY_INV)
    #its better to apply adapotive threshold so it can adjust to room lighting
    thresImg=cv2.adaptiveThreshold(blurImg,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY_INV,11,2)
#     cv2.adaptiveThreshold(
#     grayImg,              # input grayscale image
#     255,                  # maximum value (white)
#     cv2.ADAPTIVE_THRESH_GAUSSIAN_C,  # method to calculate threshold for each region
#     cv2.THRESH_BINARY,    # type of threshold (white for objects, black for background)
#     11,                   # blockSize → size of small regions (must be odd, like 11x11 pixels)
#     2                     # constant C → subtracted from the mean, fine-tunes brightness
# )
#remove small noises using kernal 
    kernal=cv2.getStructuringElement(cv2.MORPH_RECT,(5,5)) #this 5 X 5 matrix ,we can choose shape of kernal like ellipse or rectangle so morph is used fro that 
    #noise in here is black or white spots in binary image
#     0 0 0 0 0
#     0 1 0 1 0   ← the 0s inside white areas or tiny isolated 1s are noise
#     0 0 1 0 0
#     0 0 0 0 0
#Small black spots inside white regions = holes
    thresImg=cv2.morphologyEx(thresImg,cv2.MORPH_CLOSE,kernal,iterations=2)
    #morphologyEX this opencv funtion it is used to fill gaps which leads to removing noise making the edges thicker or smother so its like cleaning
    #“Hey OpenCV, I want to do a morphological operation on this image.”
    #It doesn’t do anything by itself — you tell it what operation to perform (MORPH_CLOSE, MORPH_OPEN, MORPH_DILATE, etc.) and it applies that to the image.
    #need to finds the contours
    contours,_=cv2.findContours(thresImg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    min_area=500
    count=0
    filterd_contours=[]
    for ctn in contours:
        if cv2.contourArea(ctn)>min_area: 
            filterd_contours.append(ctn)
    for f_ctn in filterd_contours:
        x,y,w,h=cv2.boundingRect(f_ctn)
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
    count=len(filterd_contours)
    cv2.imshow('live object',frame)
    if(cv2.waitKey(1)&0xFF ==ord('q')):
        break
videoCapture.release()
cv2.destroyAllWindows()
    

