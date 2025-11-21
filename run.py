from ultralytics import YOLO

model = YOLO("runs/detect/custom_model_v15/weights/best.pt")

model.predict(
    source="D:\minor\images.jpeg",   # put your image path here
    save=True,
    device="cpu"   # Python 3.12 → no GPU
)
