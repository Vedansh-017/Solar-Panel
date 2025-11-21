from ultralytics import YOLO
import torch

if __name__ == "__main__":
    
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
        workers=0,          # IMPORTANT for Windows
        device=0,           # GPU
        name="custom_model_v1",
    )

    # ------------------------------------------------------
    # 3. VALIDATE THE MODEL
    # ------------------------------------------------------
    metrics = model.val(
        data="data.yaml",
        device=0
    )
    print("Validation results:", metrics)

    # ------------------------------------------------------
    # 4. RUN INFERENCE ON TEST IMAGES
    # ------------------------------------------------------
    model.predict(
        source="D:/minor/train/images",      # folder of test images
        save=True,                    # save predictions
        save_txt=True,                # save YOLO label predictions
        project="inference_results",
        name="test_output", 
        device=0,
        freeze=10
    )
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)

    # model = model.device()
    # ------------------------------------------------------
    # 5. EXPORT MODEL (optional)
    # ------------------------------------------------------
    model.export(format="onnx")


