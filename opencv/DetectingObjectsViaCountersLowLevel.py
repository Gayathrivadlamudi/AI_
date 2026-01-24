#a contour is simply a curve joining all the continuous points along the boundary of an object that has the same color or intensity.
import cv2
img=cv2.imread('h3.webp')
# we will change the image to the gray color so that it can identify the objects easily
grayImg=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#it applys the threshold
#actually threshold returns two values one is threshold value we are applying and other is threshold images if we want to ignore the return value we will keep _
_,thres_img=cv2.threshold(grayImg,150,255,cv2.THRESH_BINARY_INV) #it makes the image just black and white
counters,_=cv2.findContours(thres_img,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
#cv2.findcounters it detects the boundaries of objects
#cv2.RETR_EXTERNAL it detect only outer boundaries (ignores hole objects)
#cv2.CHAIN_APPROX_NONE it only keeps neccessary points and remove all the unncessary points that it keeps the points which can define the shape instead of storing more points
#instead of storing all points on the edge we store corner edges
count=len(counters)
print("object counts,",count)
# When you use cv2.findContours(), it finds every contour —
# that means not just your actual objects (like coins, stones, etc.),
# but also tiny unwanted spots — like dust, small reflections, or noise.
# If we don’t remove those, they’ll be counted as extra objects, which gives a wrong count ❌
#cv2.contourArea this finsds the area of each contour(object)
#small tiny dots=tiny area
#real objects=large area
#so we sent min_area and only contours which have area greater than min_area are counted as objects
min_area=100
count=0
for cnt in counters:
    if cv2.contourArea(cnt)>min_area:
        count+=1
#drawing contours
cv2.drawContours(img,counters,-1,(0,255,0),2)
cv2.imshow('objects',img)
cv2.waitKey(0)
cv2.destroyAllWindows()
