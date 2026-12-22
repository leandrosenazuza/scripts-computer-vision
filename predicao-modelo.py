import os
import sys

from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "teste3.JPG")
MODEL_PATH = os.path.join(BASE_DIR, "best.pt")

if not os.path.exists(MODEL_PATH):
    sys.exit(
        "Arquivo best.pt não encontrado. "
        "Adicione nessa pasta o peso YOLO treinado, com o nome exato best.pt."
    )

model = YOLO(MODEL_PATH)
model.predict(IMAGE_PATH, save=True, save_txt=True)
