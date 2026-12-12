import joblib
from config import MODEL_PATH

def load_model():
    """Загружает модель из файла joblib"""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Модель не найдена по пути: {MODEL_PATH}")
    return joblib.load(MODEL_PATH)