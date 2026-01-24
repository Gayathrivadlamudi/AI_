#a color space is way to represent colors in numbers so computer can understand
# BGR → Default in OpenCV (Blue, Green, Red)

# RGB → Red, Green, Blue (used in most other libraries like matplotlib)

# Grayscale → Only shades of gray (0=black, 255=white)

# HSV → Hue, Saturation, Value; useful for color detection
import cv2
import numpy as np
img=cv2.imread('h3.webp')
if img is None:
    print('no image')
    exit()
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
print('original',img.shape)
print('g',gray.shape)
# img.shapes gives information abou
# height = number of rows (top to bottom)
# width = number of columns (left to right)
# channels = number of color components per pixel (like B, G, R) 
print('h',hsv.shape)
print('r',rgb.shape)

#dispaly images
cv2.imshow('original bgr',img)
cv2.imshow('g',gray)
cv2.imshow('h',hsv)
cv2.imshow('r',rgb)

cv2.waitKey(0)
cv2.destroyAllWindows()