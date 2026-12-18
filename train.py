
import cv2
import os
import numpy as np

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

dataset_path = "dataset"

if not os.path.exists(dataset_path):
    print("Dataset folder not found!")
    exit()

for student_id in os.listdir(dataset_path):

    student_folder = os.path.join(
        dataset_path, student_id
    )

    if not os.path.isdir(student_folder):
        continue

    for image_name in os.listdir(student_folder):

        image_path = os.path.join(
            student_folder, image_name
        )

        image = cv2.imread(
            image_path, cv2.IMREAD_GRAYSCALE
        )

        if image is None:
            continue

        image = cv2.resize(image, (200, 200))

        faces.append(image)
        labels.append(int(student_id))

if len(faces) == 0:
    print("No training images found!")
    exit()

labels = np.array(labels, dtype=np.int32)

recognizer.train(faces, labels)

os.makedirs("trainer", exist_ok=True)

recognizer.save("trainer/face_model.yml")

print("Face recognition training completed!")
print("Total training images:", len(faces))
