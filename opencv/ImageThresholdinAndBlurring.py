#Thresholding is a way to simplify an image by converting it into just black and white
# Thresholding is a way to simplify an image by turning it into black and white.
# It’s like asking: “Is this pixel dark or bright?”
# If it’s bright → make it white
# If it’s dark → make it black
# In other words, thresholding converts a grayscale image into a binary image.
# Useful for:
# Detecting edges
# Detecting shapes
# Preparing images for computer vision tasks like contour detection
import cv2
resizeImg=cv2.imread('h3.webp')
img=cv2.resize(resizeImg,(150,150))
grayImage=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret,binary=cv2.threshold(grayImage,127,255,cv2.THRESH_BINARY)#here 127 is threshold if pixel value>127 it convert it into 255(white) or else black
ret,binary1=cv2.threshold(grayImage,100,180,cv2.THRESH_BINARY_INV)
bluuredImg=cv2.GaussianBlur(img,(9,9),0)#3,3 is kernal size bigger the kernal bigger the blur,0 standard devialto letsopencv  automaticaally calucalte

#convert the image to gray because we just need brightness not color
#we need to remove noice which helps avoiding fake edges this we can do by blurring the image
#here we give two numbres
#for example 200 the pixwls above 200 is a strongedge
#below 100 is no edge if the pixel value between thsoe then it will be light edge


detectedEdges=cv2.Canny(bluuredImg,100,255)
cv2.imshow('b1',binary)
cv2.imshow('b3',binary1)
cv2.imshow('blurr',bluuredImg)
cv2.imshow('edgeDetection',detectedEdges)
cv2.waitKey(0)
cv2.destroyAllWindows()
