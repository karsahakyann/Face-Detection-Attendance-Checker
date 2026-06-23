import json
import os
import pandas as pd
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, Float, text

engine = create_engine("mysql+pymysql://root@localhost:3306/capstone_db")
metadata = MetaData()

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS Embeddings"))


columns = [
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('student_id', Integer, nullable=False)
] + [Column(f'component_{i}', Float, nullable=False) for i in range(1, 513)]

embeddings_table = Table('Embeddings', metadata, *columns)
metadata.create_all(engine)
print("Embeddings table recreated with 512 components.")

with open(os.path.join(os.path.dirname(__file__), '..', 'face_embeddings_vggface2.json'), "r") as f:
    embeddings = json.load(f)

rows = []
name_to_id = {}

for key, vector in embeddings.items():
    full_name = key.split("_")[0]

    if full_name in name_to_id:
        student_id = name_to_id[full_name]
    else:
        with engine.connect() as conn:
            result = conn.execute(
                text("SELECT id FROM students WHERE full_name = :full_name"),
                {"full_name": full_name}
            ).fetchone()

        if result:
            student_id = result[0]
            name_to_id[full_name] = student_id
        else:
            print(f"Student not found: {full_name}")
            continue

    rows.append([student_id] + vector)


if rows:
    df = pd.DataFrame(rows, columns=["student_id"] + [f"component_{i}" for i in range(1, 513)])
    df.to_sql("Embeddings", con=engine, if_exists="append", index=False)
    print(f"Inserted {len(rows)} embeddings into Embeddings table.")
else:
    print("No embeddings inserted.")