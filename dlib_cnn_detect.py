import dlib
import cv2
import os
import time

def dlib_cnn_face_detection_folder(input_folder, output_folder, model_path="mmod_human_face_detector.dat"):
    cnn_face_detector = dlib.cnn_face_detection_model_v1(model_path)

    os.makedirs(output_folder, exist_ok=True)

    start_time = time.time()

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            image_path = os.path.join(input_folder, filename)
            image = cv2.imread(image_path)

            if image is None:
                print(f"Error: Could not read image {filename}")
                continue

            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            faces = cnn_face_detector(rgb_image, 1)

            for face in faces:
                x = face.rect.left()
                y = face.rect.top()
                w = face.rect.width()
                h = face.rect.height()
                cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(image, f"Conf: {face.confidence:.2f}", (x, y - 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                cv2.putText(image, f"W:{w} H:{h}", (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            output_image_path = os.path.join(output_folder, filename)
            cv2.imwrite(output_image_path, image)

            print(f"{filename}: {len(faces)} faces detected")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\nTotal running time: {total_time:.2f} seconds")


input_folder_path = os.path.join(os.path.dirname(__file__), 'Dataset')
output_folder_path = os.path.join(os.path.dirname(__file__), 'output_cnn')

dlib_cnn_face_detection_folder(input_folder_path, output_folder_path, model_path="mmod_human_face_detector.dat")