from ultralytics import YOLO

# Create a new YOLO model from scratch
model = YOLO("yolo11n.yaml").load("yolo11n.pt")

