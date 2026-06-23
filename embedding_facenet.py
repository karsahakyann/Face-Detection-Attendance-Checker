import cv2
import torch
import json
import numpy as np
import os
from facenet_pytorch import MTCNN, InceptionResnetV1
from PIL import Image

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
facenet = InceptionResnetV1(pretrained="vggface2").eval().to(device)

EMBEDDINGS_FILE = "face_embeddings_vggface2.json"
SKIPPED_LOG = "skipped_images.txt"

def load_embeddings():
    if os.path.exists(EMBEDDINGS_FILE):
        with open(EMBEDDINGS_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_embeddings(embeddings):
    with open(EMBEDDINGS_FILE, "w") as f:
        json.dump(embeddings, f, indent=4)

def extract_face_embedding(face_image):
    if face_image is None:
        return None

    face_pil = Image.fromarray(face_image).resize((160, 160))
    face_tensor = torch.tensor(np.array(face_pil)).permute(2, 0, 1).float() / 255.0
    face_tensor = face_tensor.unsqueeze(0).to(device)

    with torch.no_grad():
        embedding = facenet(face_tensor).cpu().numpy().flatten().tolist()
    return embedding

def process_faces_in_folder(folder_path, show_faces=False):
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return

    detector = MTCNN(keep_all=True, thresholds=[0.5, 0.6, 0.6], device=device)
    embeddings = load_embeddings()
    face_count = 0
    skipped_files = []

    for filename in os.listdir(folder_path):
        if not filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            continue

        image_path = os.path.join(folder_path, filename)
        image = cv2.imread(image_path)

        if image is None:
            print(f"Skipping {filename}: Cannot read image.")
            skipped_files.append(filename)
            continue

        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        boxes, probs = detector.detect(rgb_image)

        if boxes is None or len(boxes) == 0:
            print(f"No faces detected in {filename}.")
            skipped_files.append(filename)
            continue

        for i, box in enumerate(boxes):
            x1, y1, x2, y2 = [int(coord) for coord in box]
            x1, y1 = max(0, x1), max(0, y1)
            x2, y2 = min(x2, rgb_image.shape[1]), min(y2, rgb_image.shape[0])

            face_crop = rgb_image[y1:y2, x1:x2]
            if face_crop.size == 0:
                print(f"Skipping empty crop in {filename}")
                skipped_files.append(filename)
                continue

            if show_faces:
                cv2.imshow(f"Cropped Face {face_count + 1}", cv2.cvtColor(face_crop, cv2.COLOR_RGB2BGR))
                cv2.waitKey(0)
                cv2.destroyAllWindows()

            embedding = extract_face_embedding(face_crop)
            if embedding:
                file_basename = os.path.splitext(filename)[0]
                embeddings[file_basename] = embedding
                print(f"Embedding saved for {file_basename} from {filename}")
                face_count += 1
                break

    save_embeddings(embeddings)

    # Save skipped images
    if skipped_files:
        with open(SKIPPED_LOG, "w") as log:
            for file in skipped_files:
                log.write(file + "\n")
        print(f"{len(skipped_files)} images skipped. See '{SKIPPED_LOG}'.")

    print(f"Process completed! {face_count} faces processed and saved.")

# Run it
process_faces_in_folder("output_mtcnn", show_faces=False)