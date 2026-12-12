import joblib
import os
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Создаем папку для моделей, если её нет
os.makedirs("models", exist_ok=True)

# Загружаем датасет Iris (4 признака)
X, y = load_iris(return_X_y=True)

# Обучаем модель
model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X, y)

# Сохраняем модель в файл
joblib.dump(model, "models/classifier.joblib")
print("Модель успешно обучена и сохранена в models/classifier.joblib")