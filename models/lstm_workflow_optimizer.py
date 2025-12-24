import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.callbacks import EarlyStopping

# Load IoT sensor data
df = pd.read_csv("data/iot_sensor_data.csv")

# Select features and target
features = df[["temperature", "vibration", "throughput"]]
target = df["defect_rate"]

# Scale features
scaler = MinMaxScaler()
features_scaled = scaler.fit_transform(features)

# Create time-series windows
SEQ_LEN = 10
X, y = [], []

for i in range(SEQ_LEN, len(features_scaled)):
    X.append(features_scaled[i-SEQ_LEN:i])
    y.append(target.iloc[i])

X = np.array(X)
y = np.array(y)

# Build LSTM model
model = Sequential([
    LSTM(64, input_shape=(X.shape[1], X.shape[2])),
    Dense(1)
])

model.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)

# Early stopping to avoid overfitting
early_stop = EarlyStopping(
    monitor="loss",
    patience=3,
    restore_best_weights=True
)

# Train model
history = model.fit(
    X, y,
    epochs=10,
    batch_size=32,
    callbacks=[early_stop],
    verbose=1
)

print("✅ LSTM model trained successfully")
print(f"Final training MAE: {history.history['mae'][-1]:.4f}")
