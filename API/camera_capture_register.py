import cv2
import torch
import os
import sys
import json
import numpy as np
from PIL import Image
from facenet_pytorch import MTCNN, InceptionResnetV1

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
mtcnn = MTCNN(image_size=160, device=device)
model = InceptionResnetV1(pretrained='vggface2').eval().to(device)

if len(sys.argv) != 3:
    print("Usage: python camera_capture_register.py <save_dir> <prefix>")
    sys.exit(1)

save_dir, prefix = sys.argv[1], sys.argv[2]
os.makedirs(save_dir, exist_ok=True)

cap = cv2.VideoCapture(0)
print("📸 Press 's' to save photo, 'q' to quit.")

counter = 0
while counter < 3:
    ret, frame = cap.read()
    if not ret:
        continue
    cv2.imshow("Camera - Press 's' to take photo", frame)
    key = cv2.waitKey(1)
    if key == ord('s'):
        img_path = os.path.join(save_dir, f"{prefix}_{counter+1}.jpg")
        cv2.imwrite(img_path, frame)
        print(f"✅ Saved {img_path}")
        counter += 1
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()