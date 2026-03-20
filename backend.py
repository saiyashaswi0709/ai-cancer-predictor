from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import numpy as np
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.losses import BinaryCrossentropy

app = FastAPI()

class InputData(BaseModel):
    tumor_size: float
    age: int

# Training data
X = np.array([
    [4.5, 50],[2.0, 25],[6.5, 60],[1.5, 30],
    [7.0, 55],[3.0, 40],[5.5, 65],[2.2, 35],
    [6.8, 70],[1.0, 22],[5.0, 45],[3.5, 33],
    [7.5, 68],[2.8, 29],[6.2, 59],[1.8, 27]
])

y = np.array([
    [1],[0],[1],[0],[1],[0],[1],[0],
    [1],[0],[1],[0],[1],[0],[1],[0]
])

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = Sequential([
    Dense(2, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(loss=BinaryCrossentropy(), optimizer=Adam())
model.fit(X_scaled, y, epochs=200, verbose=0)

@app.post("/predict")
def predict(data: InputData):
    input_array = np.array([[data.tumor_size, data.age]])
    scaled = scaler.transform(input_array)
    prediction = model.predict(scaled)[0][0]

    return {
        "prediction": float(prediction),
        "result": "Consult doctor" if prediction >= 0.5 else "Safe"
    }

app.mount("/", StaticFiles(directory="static", html=True), name="static")