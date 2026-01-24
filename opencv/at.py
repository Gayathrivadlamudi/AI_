import cv2
import pandas as pd
from datetime import datetime
import os

# Create folder for photos
os.makedirs("Attendance_photos", exist_ok=True)

# Load face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Start webcam
videoCapture= cv2.VideoCapture(0)

while True:
    name = input("Enter your name (or type 'exit' to quit): ")
    if name.lower() == "exit":
        break

    print("Show your face to the camera... Press 'q' after capturing.")

    captured = False

    while True:
        ret, frame = videoCapture.read()
        if not ret:
            print("Camera error!")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.2, 5)

        for (x, y, w, h) in faces:
            # Draw box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            if not captured:
                # Crop face only
                cropped_face = frame[y:y+h, x:x+w]

                # Save face photo
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                filename = f"Attendance_photos/{name}_{timestamp}.png"
                cv2.imwrite(filename, cropped_face)

                # Save attendance to CSV (only latest entry)
                df = pd.DataFrame([[name, timestamp]], columns=["Name", "Date"])
                df.to_csv("attendance.csv", mode="a", index=False, header=not os.path.exists("attendance.csv"))

                print("Attendance recorded.")
                captured = True

        cv2.imshow("Attendance", cropped_face)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release webcam and close windows
videoCapture.release()
cv2.destroyAllWindows()
