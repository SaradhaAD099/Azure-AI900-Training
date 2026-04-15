from ultralytics import YOLO
model=YOLO("yolov8n.pt")
model.predict(source="C:\\Users\\saran\\OneDrive\\Pictures\\Screenshots", show=True, save=True)