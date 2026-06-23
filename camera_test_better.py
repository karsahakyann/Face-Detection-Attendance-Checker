import cv2
import torch
import numpy as np
import json
import time
from facenet_pytorch import MTCNN, InceptionResnetV1
from sqlalchemy import create_engine, text
from datetime import date


device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

mtcnn = MTCNN(keep_all=True, min_face_size=20, thresholds=[0.6, 0.7, 0.7], device=device)
model = InceptionResnetV1(pretrained='vggface2').eval().to(device)
COURSE_ID = 13
THRESHOLD = 0.8
DETECTION_INTERVAL = 2


with open("face_embeddings_vggface2.json", "r") as f:
    saved_embeddings = json.load(f)

engine = create_engine("mysql+pymysql://root@localhost:3306/capstone_db")


embedding_data = []
for key, emb in saved_embeddings.items():
    full_name = key.split("_")[0]
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT aua_id FROM students WHERE full_name = :name"),
            {"name": full_name}
        ).fetchone()
        aua_id = result[0] if result else "Unknown"
    vector = torch.tensor(emb, dtype=torch.float32).to(device)
    embedding_data.append({"name": full_name, "aua_id": aua_id, "embedding": vector})


recorded_aua_ids = set()
first_detection_time = None
frame_count = 0
detected_faces = []


cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FPS, 30)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.convertScaleAbs(frame, alpha=1.2, beta=10)
    frame_count += 1
    current_faces = []

    if frame_count % DETECTION_INTERVAL == 0:
        boxes, _ = mtcnn.detect(frame)
        if boxes is not None:
            for box in boxes:
                x1, y1, x2, y2 = map(int, box)
                face = frame[y1:y2, x1:x2]
                if face.size == 0:
                    continue

                face_resized = cv2.resize(face, (160, 160))
                face_tensor = torch.tensor(face_resized).permute(2, 0, 1).unsqueeze(0).float() / 255.0
                face_tensor = face_tensor.to(device)

                with torch.no_grad():
                    emb = model(face_tensor)[0]

                min_dist = float("inf")
                identity = "Unknown"
                aua_id = ""

                for item in embedding_data:
                    dist = torch.norm(emb - item["embedding"]).item()
                    if dist < min_dist:
                        min_dist = dist
                        identity = item["name"]
                        aua_id = item["aua_id"]

                if min_dist < THRESHOLD:
                    label = f"{identity}, {aua_id}"
                    color = (0, 255, 0)

                    if aua_id not in recorded_aua_ids:
                        with engine.begin() as conn:
                            result = conn.execute(
                                text("SELECT id FROM students WHERE aua_id = :aua_id"),
                                {"aua_id": aua_id}
                            ).fetchone()

                            if result:
                                student_id = result[0]
                                today = date.today()

                                attendance_check = conn.execute(
                                    text("""
                                        SELECT * FROM attendance
                                        WHERE student_id = :sid AND course_id = :cid AND date = :dt
                                    """),
                                    {"sid": student_id, "cid": COURSE_ID, "dt": today}
                                ).fetchone()

                                if not attendance_check:
                                    conn.execute(
                                        text("""
                                            INSERT INTO attendance (student_id, course_id, date, status)
                                            VALUES (:sid, :cid, :dt, 'P')
                                        """),
                                        {"sid": student_id, "cid": COURSE_ID, "dt": today}
                                    )
                                    print(f"✅ Attendance recorded for {identity}")
                                else:
                                    print(f"ℹ️ Already marked for {identity}")
                        recorded_aua_ids.add(aua_id)
                        first_detection_time = time.time()
                else:
                    label = "Unknown"
                    color = (0, 0, 255)

                current_faces.append({
                    "box": (x1, y1, x2, y2),
                    "label": label,
                    "color": color
                })

        detected_faces = current_faces

    for face_data in detected_faces:
        x1, y1, x2, y2 = face_data["box"]
        label = face_data["label"]
        color = face_data["color"]
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    if first_detection_time and (time.time() - first_detection_time > 4):
        print("🕔 Exiting after 4 seconds from first match.")
        break

    cv2.imshow("Face Recognition - Attendance", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("❌ Exit requested.")
        break

cap.release()
cv2.destroyAllWindows()