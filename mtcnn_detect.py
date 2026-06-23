from facenet_pytorch import MTCNN
import cv2
import os
import time
from PIL import Image
import numpy as np

def detect_and_save_best_face(input_folder, output_folder, min_confidence=0.90, min_size=60):
    detector = MTCNN(keep_all=True, thresholds=[0.6, 0.7, 0.7], image_size=512)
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
            pil_image = Image.fromarray(rgb_image)
            boxes, probs = detector.detect(pil_image)

            if boxes is None or probs is None:
                print(f"{filename}: No faces detected.")
                continue

            height, width = image.shape[:2]
            image_center = np.array([width / 2, height / 2])
            best_score = -1
            best_box = None

            for i in range(len(boxes)):
                x1, y1, x2, y2 = boxes[i].astype(int)
                w, h = x2 - x1, y2 - y1
                confidence = probs[i]

                if confidence >= min_confidence and w >= min_size and h >= min_size:
                    face_center = np.array([(x1 + x2) / 2, (y1 + y2) / 2])
                    distance_to_center = np.linalg.norm(face_center - image_center)
                    size_score = w * h
                    total_score = size_score - 2 * distance_to_center  # Weighted scoring

                    if total_score > best_score:
                        best_score = total_score
                        best_box = (x1, y1, x2, y2)

            if best_box:
                face_crop = pil_image.crop(best_box)
                save_name = os.path.splitext(filename)[0] + "_valid.jpg"
                face_crop.save(os.path.join(output_folder, save_name))
                print(f"{filename}: 1 best face saved as {save_name}")
            else:
                print(f"{filename}: Valid faces detected, but none met criteria.")

    print(f"\nTotal running time: {time.time() - start_time:.2f} seconds")


input_folder_path = os.path.join(os.path.dirname(__file__), 'rec_dataset')
output_folder_path = os.path.join(os.path.dirname(__file__), 'output_mtcnn')

detect_and_save_best_face(input_folder_path, output_folder_path)