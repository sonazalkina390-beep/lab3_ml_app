from ml.predictor import Predictor


class PredictionService:
    def __init__(self):
        self.predictor = Predictor()

    def run(self, input_str: str) -> str:
        """
        Парсит строку, вызывает предиктор и формирует строку-результат.
        """
        # Проверка на пустую строку
        if not input_str.strip():
            raise ValueError("Ввод пустой. Введите признаки через запятую.")

        # Парсинг строки в список чисел
        try:
            features = [float(x.strip()) for x in input_str.split(',')]
        except ValueError:
            raise ValueError("Ошибка ввода: допускаются только числа, разделенные запятыми.")

        # Получение результата от ML-ядра
        result = self.predictor.predict(features)
        
        # Формирование красивого ответа
        pred = result['prediction']
        msg = f"Предсказанный класс: {pred}"
        
        if result['proba'] is not None:
            # Округляем вероятности для красивого вывода
            proba_str = ", ".join([f"{p:.2f}" for p in result['proba']])
            msg += f"\nВероятности: [{proba_str}]"
            
        return msg