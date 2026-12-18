
import cv2
from db import create_tables, get_student_name, mark_attendance
import os


def start_attendance():

    create_tables()

    # Get project folder path
    base_path = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_path, "trainer", "face_model.yml")

    if not os.path.exists(model_path):
        print("Please train the model first!")
        return

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(model_path)

    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Camera not found!")
        return

    # Store students processed in this session
    processed_ids = set()

    print("\nAttendance system started.")
    print("Press Q in the camera window to exit.")

    try:
        while True:

            ret, frame = camera.read()

            if not ret:
                print("Camera error!")
                break

            gray = cv2.cvtColor(
                frame, cv2.COLOR_BGR2GRAY
            )

            detected_faces = face_detector.detectMultiScale(
                gray, 1.3, 5
            )

            for (x, y, w, h) in detected_faces:

                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (200, 200))

                student_id, confidence = recognizer.predict(face)

                if confidence < 65:

                    name = get_student_name(student_id)

                    if name:

                        label = name
                        color = (0, 255, 0)

                        if student_id not in processed_ids:

                            message = mark_attendance(student_id)

                            print(name + ": " + message)

                            processed_ids.add(student_id)

                    else:
                        label = "Unknown"
                        color = (0, 0, 255)

                else:
                    label = "Unknown"
                    color = (0, 0, 255)

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x+w, y+h),
                    color,
                    2
                )

                cv2.putText(
                    frame,
                    label,
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    color,
                    2
                )

            cv2.imshow("Face Attendance System", frame)

            # Check keyboard input
            key = cv2.waitKey(10) & 0xFF

            if key == ord('q') or key == ord('Q'):
                print("\nClosing attendance system...")
                break

    finally:
        # Always close the camera and its window
        camera.release()
        cv2.destroyAllWindows()
        cv2.waitKey(1)

    print("Attendance system closed.")
    return


if __name__ == "__main__":
    start_attendance()
