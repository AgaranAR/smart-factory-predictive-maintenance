import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Dummy dataset generation

data = {
    'temperature': [40, 45, 80, 90, 95, 50, 88, 92],
    'vibration': [0.2, 0.3, 0.7, 0.85, 0.95, 0.25, 0.82, 0.9],
    'pressure': [80, 85, 120, 140, 145, 90, 130, 142],
    'rpm': [1200, 1300, 2200, 2500, 2800, 1500, 2400, 2700],
    'failure': [0, 0, 1, 1, 1, 0, 1, 1]
}


df = pd.DataFrame(data)

X = df[['temperature', 'vibration', 'pressure', 'rpm']]
y = df['failure']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))

joblib.dump(model, 'predictive_model.pkl')