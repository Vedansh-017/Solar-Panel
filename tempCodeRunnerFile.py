from ultralytics import YOLO

# ------------------------------------------------------
# 1. LOAD MODEL (yolov8s)
# ------------------------------------------------------
model = YOLO("yolov8s.pt")   # use yolov8n.pt for faster training

# ------------------------------------------------------
# 2. TRAIN THE MODEL
# ------------------------------------------------------
results = model.train(
    data="data.yaml",   # path to your updated dataset.yaml
    epochs=100,
    imgsz=640,
    batch=16,
    workers=2,             # Use 0 for Windows if error
    name="custom_model_v1",
)

# ------------------------------------------------------
# 3. VALIDATE THE MODEL
# ------------------------------------------------------
metrics = model.val(data="dataset.yaml")
print("Validation results:", metrics)

# ------------------------------------------------------
# 4. RUN INFERENCE ON TEST IMAGES
# ------------------------------------------------------
model.predict(
    source="../test/images",      # folder of test images
    save=True,                    # save predictions
    save_txt=True,                # save YOLO label predictions
    project="inference_results",
    name="test_output"
)

# ------------------------------------------------------
# 5. EXPORT MODEL (optional)
# ------------------------------------------------------
model.export(format="onnx")     # options: "onnx", "engine", "torchscript", "coreml"
