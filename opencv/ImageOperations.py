# Think of an image like a big grid made of many small boxes (pixels).
# Each small box (pixel) has three numbers — one for Blue, one for Green, and one for Red (B, G, R).

# Example:
# [255, 0, 0] → full blue pixel
# [0, 255, 0] → full green pixel
# [255, 255, 255] → white pixel

# So image operations just mean changing these numbers in different ways to mix, blend, or modify images.
import cv2
img1=cv2.imread('white.png')
img2=cv2.imread('blue.png')
#if we dont resize the image it wil l give errro because
# Every pixel in one image is paired with the pixel at the same position in the other image.
# OpenCV works pixel by pixel.
#This works only if the images are the same size!
img11=cv2.resize(img1,(img2.shape[1],img2.shape[0]))
bit_and=cv2.bitwise_and(img11,img2)#if both images have whites spots then it keeps it as white or else ignores
bit_or=cv2.bitwise_or(img11,img2)
blended = cv2.addWeighted(img11, 0.5, img2, 0.5, 0) #0.5,0.5 are wights like "Take 50% of img1 and 50% of img2, and combine them."
#If you change weights (like 0.7 and 0.3), one image becomes more dominant.



mask=cv2.imread('personMask.png',0)#converts to grayscale
im=cv2.imread('personSource.png')
imResized=cv2.resize(im,(500,500))
mask = cv2.resize(mask, (imResized.shape[1], imResized.shape[0]))
imgRes=cv2.bitwise_and(imResized,imResized,mask=mask)

#think mask as a filiter it decides which part of image to be visible we want mask because sometimes we only want to work with somepart of the image
#to detec faces highlet an object like that


cv2.imshow('ori',imResized)
cv2.imshow('mas',mask)
cv2.imshow('imgres',imgRes)





# What happens visually

# Example:

# Pixel img1	Pixel img2	AND Result
# [255, 0, 0] (blue)	[255,255,255] (white)	[255,0,0] (blue)
# [0,255,0] (green)	[0,255,255] (cyan)	[0,255,0] (green)
# [100,150,200]	[50,200,100]	[32,136,72]

# ✅ Notice: the result is not simply “white or black”, it’s a new color created by combining the channels.

# AND → keeps common bits, often makes colors darker.

# OR → combines bits, often makes colors brighter.

# XOR → highlights differences.

# Bitwise operations are like pixel-level math, not “masking” unless you use a binary mask.

# With colored images, the result is often a blended-looking or darkened image, not a clean black-and-white or overlay effect.
# cv2.imshow('bitAnd',bit_and)
# cv2.imshow('bit_or',bit_or)
# cv2.imshow('bled',blended)
cv2.waitKey(0)
cv2.destroyAllWindows()
