from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, 
                               QLineEdit, QPushButton, QLabel)
from desktop.worker import PredictWorker

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ML Предсказатель (PySide6)")
        self.resize(450, 200)

        # Центральный виджет и компоновка (Задание 2)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Поле ввода
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Признаки через запятую (например: 5.1, 3.5, 1.4, 0.2)")
        layout.addWidget(self.input_field)

        # Кнопка "Предсказать"
        self.btn_predict = QPushButton("Предсказать")
        self.btn_predict.clicked.connect(self.on_predict_clicked)
        layout.addWidget(self.btn_predict)

        # Кнопка "Очистить"
        self.btn_clear = QPushButton("Очистить")
        self.btn_clear.clicked.connect(self.on_clear_clicked)
        layout.addWidget(self.btn_clear)

        # Метка для результата
        self.result_label = QLabel("Результат появится здесь")
        self.result_label.setWordWrap(True) # Чтобы длинный текст переносился
        layout.addWidget(self.result_label)

        self.worker = None

    def on_predict_clicked(self):
        """Обработчик нажатия кнопки Предсказать"""
        text = self.input_field.text()
        
        # Блокируем кнопку и показываем статус (Задание 3)
        self.btn_predict.setEnabled(False)
        self.result_label.setText("Вычисление... (поток работает)")

        # Создаем рабочий поток
        self.worker = PredictWorker(text)
        
        # Соединяем сигналы со слотами
        self.worker.finished_ok.connect(self.on_success)
        self.worker.failed.connect(self.on_error)
        
        # Запускаем поток
        self.worker.start()

    def on_success(self, result: str):
        """Слот для успешного завершения"""
        self.result_label.setText(result)
        self.btn_predict.setEnabled(True) # Разблокируем кнопку

    def on_error(self, error_msg: str):
        """Слот для обработки ошибок (Задание 5)"""
        self.result_label.setText(f"Ошибка: {error_msg}")
        self.btn_predict.setEnabled(True) # Разблокируем кнопку

    def on_clear_clicked(self):
        """Обработчик кнопки Очистить"""
        self.input_field.clear()
        self.result_label.setText("Результат появится здесь")