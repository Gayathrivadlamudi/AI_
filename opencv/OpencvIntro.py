#opencv is a freelibrary and by this we can work with images and videos
#with opencv we can
#1)read and write images and videos
#2)change size,rotate,crop
#3)detect faces,edges,shapes
#4)and can do advanced computer-vision also
import cv2
img=cv2.imread('h3.webp')
#Every pixel is stored as a number:
if img is None:
    print("There is no fucking images")
else:
    cv2.imshow('Original',img)
cv2.imwrite('output.jpg', img)#Saves the image stored in img to your computer.and it Returns True if successful, False if it fails.
key=cv2.waitKey(0)#this will wait and display image until the user pressed any key after pressing the key the img will be derstroyes
if key==27: #27 in python is esc key
    print('esc press,clossing')
cv2.destroyAllWindows



