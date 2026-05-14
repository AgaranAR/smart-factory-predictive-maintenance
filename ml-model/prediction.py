import joblib

model = joblib.load('predictive_model.pkl')

sample = [[92, 0.91, 145, 2750]]

prediction = model.predict(sample)

print(prediction)