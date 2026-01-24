import cv2
img=cv2.imread('h3.webp') #it converts the image into numpys that is collection of matrices
#resize an image
cv2.imshow('ori',img)
print('original size',img.shape)
resized=cv2.resize(img,(300,300))
cv2.imshow('resized',resized)
print('resized shape',resized.shape)
#slicing as the image is in arrays we can do slicing easy first slicing for top to botton and next one is for left to right
#img[y1:y2, x1:x2]
cropped=img[50:200,100:250]
cv2.imshow('cropped',cropped)
rotated=cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
cv2.imshow('roate',rotated)   
cv2.waitKey(0)
cv2.destroyAllWindows