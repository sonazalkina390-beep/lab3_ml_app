import time
from PySide6.QtCore import QThread, Signal
from services.prediction_service import PredictionService


class PredictWorker(QThread):
    # Пользовательские сигналы
    finished_ok = Signal(str)
    failed = Signal(str)

    def __init__(self, input_str: str):
        super().__init__()
        self.input_str = input_str

    def run(self):
        """Метод, выполняющийся в фоновом потоке."""
        time.sleep(2)  # Искусственная задержка для проверки отзывчивости GUI
        
        try:
            service = PredictionService()
            result = service.run(self.input_str)
            self.finished_ok.emit(result)
        except Exception as e:
            self.failed.emit(str(e))