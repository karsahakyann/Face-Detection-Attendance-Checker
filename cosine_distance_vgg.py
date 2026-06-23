import json
import numpy as np
from itertools import combinations
from sklearn.metrics.pairwise import cosine_similarity

EMBEDDINGS_FILE = "face_embeddings_vggface2.json"
THRESHOLD = 0.4

def load_embeddings():
    try:
        with open(EMBEDDINGS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error loading embeddings: {e}")
        return {}

def cosine_distance(a, b):
    """Returns cosine distance (1 - cosine similarity)"""
    return 1 - cosine_similarity([a], [b])[0][0]

def compare_all_embeddings():
    embeddings = load_embeddings()
    if len(embeddings) < 2:
        print("Not enough embeddings to compare.")
        return

    print(f"\n🔍 Comparing {len(embeddings)} embeddings (Cosine Distance):\n")

    for (name1, emb1), (name2, emb2) in combinations(embeddings.items(), 2):
        dist = cosine_distance(np.array(emb1), np.array(emb2))

        if dist < THRESHOLD:
            message = "The same person"
        else:
            message = "Not the same person"

        print(f"{name1} ↔ {name2}: Cosine Distance = {dist:.4f} → {message}")

# Run
compare_all_embeddings()