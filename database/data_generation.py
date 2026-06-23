import os
import random

folder_path = os.path.join(os.path.dirname(__file__), '..', 'rec_dataset')

try:
    all_files = os.listdir(folder_path)
except FileNotFoundError:
    print(f"Folder not found: {folder_path}")
    exit()

names = [f.split('_')[0].strip() for f in all_files if '_' in f]
unique_names = sorted(set(names))

print("Unique full names:")
for name in unique_names:
    print(name)

used_ids = set()
students = []

for full_name in unique_names:
    split_name = full_name.split()
    if len(split_name) < 2:
        print(f"Skipped (not a full name): {full_name}")
        continue

    first_name, last_name = split_name[0], split_name[1]

    while True:
        random_number = f"0{random.randint(0, 999999):06d}"
        if random_number not in used_ids:
            used_ids.add(random_number)
            break

    student_id = last_name[:2].upper() + random_number
    email = f"{first_name.lower()}_{last_name.lower()}@edu.aua.am"
    students.append((full_name, student_id, email))

print("\nGenerated Student IDs and Emails:\n")
for full_name, sid, email in students:
    print(f"{full_name} | {sid} | {email}")