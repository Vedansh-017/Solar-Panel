import os
import glob

# -------------------------------
# CLASS MAPPING (ID → NEW ID)
# Modify only if your old dataset uses wrong IDs
# -------------------------------
class_map = {
    0: 0,  # Bird Drop -> Bird Drop
    1: 1,  # Defective -> Physical Damage
    2: 2,  # Dusty -> Dusty
    3: 3,  # Non-Defective -> Clean
    4: 4   # Snow -> Snow
}

def polygon_to_bbox(points):
    xs = points[0::2]
    ys = points[1::2]
    
    xmin = min(xs)
    xmax = max(xs)
    ymin = min(ys)
    ymax = max(ys)

    xc = (xmin + xmax) / 2
    yc = (ymin + ymax) / 2
    w = xmax - xmin
    h = ymax - ymin

    return xc, yc, w, h


def convert_folder(label_path):
    txt_files = glob.glob(os.path.join(label_path, "*.txt"))
    print(f"Found {len(txt_files)} label files in {label_path}")

    for file_path in txt_files:
        new_lines = []

        with open(file_path, "r") as f:
            lines = f.readlines()

        for line in lines:
            values = line.strip().split()

            old_class = int(values[0])
            new_class = class_map[old_class]     # Apply class rename

            numbers = list(map(float, values[1:]))

            xc, yc, w, h = polygon_to_bbox(numbers)

            new_line = f"{new_class} {xc} {yc} {w} {h}\n"
            new_lines.append(new_line)

        with open(file_path, "w") as f:
            f.writelines(new_lines)

    print("✔ Conversion complete!")


# ---------------------------
# paths to labels
# ---------------------------
train_labels = r"D:/minor/train/labels"
valid_labels = r"D:/minor/valid/labels"
test_labels = r"D:/minor/test/labels"

convert_folder(train_labels)
convert_folder(valid_labels)
convert_folder(test_labels)
