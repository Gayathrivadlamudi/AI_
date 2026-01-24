# import cv2 #opencv library, used for reading images/videos we can work with images and videos with this library
# import cvlib as cvlibb #high level library which helps to detect the object easily
# from cvlib.object_detection import draw_bbox #draws boxes around detected objects
# #for this to work we need to install pip install cvlib tensorflow opencv-python
# #cvilib this is object detection library
# #tensorflow the deep learning engine used inside cvlib
# #opencv-python this for handling images
# videoCapture=cv2.VideoCapture(0)
# while True:
#     ret,frame=videoCapture.read()
#     bbox,labels,conf=cvlibb.detect_common_objects(frame)
#     #bbox it returns cooridinates of rectangle box
#     #labels Names of detected object
#     #confidence score of detection (0 to 1)
#     output_frame=draw_bbox(frame,bbox,labels,conf)
#     #it draws rectangles  around each objects
#     #it attaches lableas and scores also
#     #show the frame
#     cv2.imshow("Object detection",output_frame)
#     if cv2.waitKey(1)&0xFF ==ord('q'):
#         break
# videoCapture.release()
# cv2.destroyAllWindows()



import cv2
from ultralytics import YOLO

# 1️⃣ Load pre-trained YOLOv8 model
model = YOLO('yolov8n.pt')  # "n" = nano, fast model

# 2️⃣ Open webcam
cap = cv2.VideoCapture(0)  # 0 = default webcam

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # 3️⃣ Detect objects
    results = model(frame) #there can be multiple objects in a single frame, but YOLO still returns only ONE result object per frame,

    # 4️⃣ Draw results on frame the result is a list so we use [0] to get our outcome

# Inside results[0] YOLO gives:
#     | Name            | Meaning                               |
# | --------------- | ------------------------------------- |
# | **coordinates** | To draw box (x1, y1, x2, y2)          |
# | **labels**      | Object names (person, bottle, car...) |
# | **confidence**  | How sure YOLO is                      |
# | **class ids**   | Numbers that map to labels            |

    annotated_frame = results[0].plot()  # YOLO draws boxes on the frame

    # 5️⃣ Show frame
    cv2.imshow("YOLOv8 Live Detection", annotated_frame)

    # 6️⃣ Exit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 7️⃣ Release resources
cap.release()
cv2.destroyAllWindows()

