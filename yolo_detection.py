from ultralytics import YOLO
import cv2
import os
import time

def yolo_face_detection_folder(input_folder, output_folder, model_path='yolov8n.pt'):
    model = YOLO(model_path)

    os.makedirs(output_folder, exist_ok=True)

    start_time = time.time()

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            image_path = os.path.join(input_folder, filename)
            image = cv2.imread(image_path)

            if image is None:
                print(f"Error: Could not read image {filename}")
                continue

            results = model.predict(image, conf=0.5)

            for result in results:
                boxes = result.boxes.xyxy.cpu().numpy()
                confidences = result.boxes.conf.cpu().numpy()
                class_ids = result.boxes.cls.cpu().numpy()

                for box, conf, cls_id in zip(boxes, confidences, class_ids):
                    x1, y1, x2, y2 = map(int, box)

                    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

                    label = f"{model.names[int(cls_id)]} {conf:.2f}"

                    cv2.putText(image, label, (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # Save processed image to output folder
            output_image_path = os.path.join(output_folder, filename)
            cv2.imwrite(output_image_path, image)

            print(f"{filename}: {len(boxes)} objects detected")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\nTotal running time: {total_time:.2f} seconds")


input_folder_path = os.path.join(os.path.dirname(__file__), 'Dataset')
output_folder_path = os.path.join(os.path.dirname(__file__), 'output_yolo')

yolo_face_detection_folder(input_folder_path, output_folder_path, model_path='yolov8n.pt')