import os
from pathlib import Path

# Базовая директория проекта (папка ml_app)
BASE_DIR = Path(__file__).resolve().parent

# Путь к сохранённой модели
MODEL_PATH = BASE_DIR / "models" / "classifier.joblib"