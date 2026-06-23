import json
import numpy as np
from scipy.spatial.distance import euclidean
from itertools import combinations
import time


EMBEDDINGS_FILE = "face_embeddings_vggface2.json"
THRESHOLD = 0.8


def load_embeddings():
    try:
        with open(EMBEDDINGS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error loading embeddings: {e}")
        return {}


def compare_all_embeddings():
    embeddings = load_embeddings()
    if len(embeddings) < 2:
        print("Not enough embeddings to compare.")
        return

    print(f"\nComparing {len(embeddings)} embeddings (Euclidean Distance):\n")

    start_time = time.time()

    for (name1, emb1), (name2, emb2) in combinations(embeddings.items(), 2):
        dist = euclidean(np.array(emb1), np.array(emb2))

        if dist < THRESHOLD:
            message = "The same person"
        else:
            message = "Not the same person"

        print(f"{name1} ↔ {name2}: Distance = {dist:.4f} → {message}")

    end_time = time.time()  # ⏱️ End timing
    elapsed = end_time - start_time
    print(f"\n⏱️ Total comparison time: {elapsed:.4f} seconds")



compare_all_embeddings()



