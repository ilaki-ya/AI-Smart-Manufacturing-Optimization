import pandas as pd
import numpy as np

# Reproducibility
np.random.seed(42)

# Number of sensor readings
rows = 2000

data = {
    "machine_id": np.random.randint(1, 6, rows),
    "temperature": np.random.normal(loc=70, scale=8, size=rows),
    "vibration": np.random.normal(loc=3, scale=0.6, size=rows),
    "throughput": np.random.normal(loc=120, scale=15, size=rows),
    "defect_rate": np.random.uniform(0, 0.08, rows)
}

df = pd.DataFrame(data)

# Save dataset
df.to_csv("data/iot_sensor_data.csv", index=False)

print("✅ IoT sensor data generated successfully!")
print(df.head())
