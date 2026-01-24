import cv2
img=cv2.imread('h3.webp')
#by using opencv we can draw shapes and put texts
cv2.line(img,(0,0),(200,200),(255,0,0),3)

#(0,0) → start point (top-left corner)
# (200,200) → end point
# (255,0,0) → color in BGR (Blue=255, Red=0, Green=0 → blue line)
# 3 → thickness of the line
resized=cv2.resize(img,(200,200))
# pt1 → Top-left corner (x1, y1) This is the first point of the rectangle.
# x1 → horizontal distance from left of image
# y1 → vertical distance from top of image
# pt2 → Bottom-right corner (x2, y2) This is the opposite corner of the rectangle.
# x2 → horizontal distance from the left edge
# y2 → vertical distance from the top edge
cv2.rectangle(resized, (50,0), (150,122), (0,255,0), 2)
cv2.imshow('facedetect',resized)
cv2.circle(img, (150,150), 50, (0,0,255), -1)
# (150,150) → center of the circle
# 50 → radius
# (0,0,255) → red color
# -1 → fill the circle (if positive number, it’s thickness)
cv2.putText(img, 'Hello', (100,100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
cv2.imshow('edited',img)
cv2.waitKey(0)
cv2.destroyAllWindows()