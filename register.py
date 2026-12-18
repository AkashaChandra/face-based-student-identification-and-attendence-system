
import cv2
import os
from db import add_student

def register_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    add_student(student_id, name)

    folder = os.path.join("dataset", student_id)
    os.makedirs(folder, exist_ok=True)

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Camera not working!")
        return

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    count = 0

    print("Look at the camera. Press Q to stop.")

    while count < 30:
        success, frame = camera.read()

        if not success:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        faces = face_cascade.detectMultiScale(
            gray, 1.3, 5
        )

        for (x, y, w, h) in faces:
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200, 200))

            count += 1

            image_path = os.path.join(
                folder, f"{count}.jpg"
            )

            cv2.imwrite(image_path, face)

            cv2.rectangle(
                frame, (x, y), (x+w, y+h),
                (0, 255, 0), 2
            )

            cv2.putText(
                frame, f"Images: {count}/30",
                (20, 30), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 255, 0), 2
            )

        cv2.imshow("Student Registration", frame)

        if cv2.waitKey(100) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()

    print(f"Registration completed! Images: {count}")

if __name__ == "__main__":
    register_student()
