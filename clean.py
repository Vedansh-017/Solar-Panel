import os

# Mapping old class → new class id
mapping = {
    0: 0,      # Bird Drop
    1: None,   # Defective removed
    2: 1,      # Dusty
    3: 2,      # Electrical Damage
    4: None,   # Non Defective removed
    5: 3,      # Physical Damage
    6: 4,      # Snow
    7: 0,      # bird drops → Bird Drop
    8: 6,      # clean → Clean
    9: None,   # dirty removed
    10: 2,     # electrical → Electrical Damage
    11: 5,     # leaves
    12: 3,     # physical → Physical Damage
}

def process_label_file(path):
    new_lines = []
    with open(path, "r") as f:
        for line in f:
            parts = line.strip().split()
            old_id = int(parts[0])

            if mapping[old_id] is None:
                continue  # Remove unwanted annotation

            new_id = mapping[old_id]
            parts[0] = str(new_id)
            new_lines.append(" ".join(parts))

    with open(path, "w") as f:
        f.write("\n".join(new_lines))

for folder in ["train/labels", "valid/labels", "test/labels"]:
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            process_label_file(os.path.join(folder, file))

print("✔ Labels updated with 7 classes successfully!")
