from ml.model_loader import load_model

class Predictor:
    def __init__(self):
        # Загружаем модель при создании экземпляра
        self.model = load_model()
        # Проверяем количество признаков, которое ожидает модель
        self.n_features = self.model.n_features_in_

    def predict(self, features: list):
        """
        Делает предсказание.
        Возвращает словарь с prediction и proba (если доступно).
        """
        # Проверка на правильное количество признаков
        if len(features) != self.n_features:
            raise ValueError(f"Ожидалось {self.n_features} признаков, получено {len(features)}")

        # Получаем предсказание класса
        prediction = self.model.predict([features])[0]
        
        # Получаем вероятности, если модель это умеет
        proba = None
        if hasattr(self.model, "predict_proba"):
            proba = self.model.predict_proba([features])[0]

        return {
            "prediction": prediction,
            "proba": proba
        }