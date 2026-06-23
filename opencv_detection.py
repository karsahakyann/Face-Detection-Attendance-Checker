import cv2
import os
import time

def detect_and_save_faces_from_folder(input_folder, output_folder):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    os.makedirs(output_folder, exist_ok=True)

    start_time = time.time()

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            image_path = os.path.join(input_folder, filename)
            image = cv2.imread(image_path)

            if image is None:
                print(f"Error: Could not read image {filename}")
                continue

            gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

            faces = face_cascade.detectMultiScale(
                gray_image,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            print(f"{filename}: {len(faces)} faces detected")

            for (x, y, w, h) in faces:
                cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
                size_text = f"W:{w}, H:{h}"
                cv2.putText(image, size_text, (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

            output_image_path = os.path.join(output_folder, filename)
            cv2.imwrite(output_image_path, image)

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\nTotal running time: {total_time:.2f} seconds")

input_folder_path = os.path.join(os.path.dirname(__file__), 'Dataset')
output_folder_path = os.path.join(os.path.dirname(__file__), 'output_opencv')

detect_and_save_faces_from_folder(input_folder_path, output_folder_path)