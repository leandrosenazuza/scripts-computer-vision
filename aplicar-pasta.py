import os
import sys

import cv2
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(BASE_DIR, "img.JPG")
model_path = os.path.join(BASE_DIR, "best.pt")

if not os.path.exists(model_path):
    sys.exit(
        "Arquivo best.pt não encontrado. "
        "Adicione nessa pasta o peso YOLO treinado, com o nome exato best.pt."
    )

image = cv2.imread(image_path)
model = YOLO(model_path)
results = model(image)

for result in results:
    boxes = result.boxes.xyxy.tolist()
    classes = result.boxes.cls.tolist()
    names = result.names
    confidences = result.boxes.conf.tolist()
    print(boxes)
    for box, cls, conf in zip(boxes, classes, confidences):
        x1, y1, x2, y2 = box
        print(cls, names[int(cls)], x1, y1, x2, y2, conf)
