# train.py
# Trains a neural network to predict landing distance from launch speed and angle

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error, r2_score

# Load the data: inputs (X) and the answer we want to predict (y)
df = pd.read_csv("data.csv")
X = df[["speed", "angle"]]
y = df["range"]

# Hold back 20% of the data the model never sees during training
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale the inputs, then feed them to a network with two hidden layers of 32 neurons
model = make_pipeline(
    StandardScaler(),
    MLPRegressor(hidden_layer_sizes=(32, 32), max_iter=2000, random_state=42),
)
model.fit(X_train, y_train)

# Test on the unseen 20%
pred = model.predict(X_test)
print(f"Mean absolute error: {mean_absolute_error(y_test, pred):.2f} m")
print(f"R² score: {r2_score(y_test, pred):.4f}")

# Plot predicted vs true landing distance
plt.scatter(y_test, pred, s=5, alpha=0.5)
plt.plot([y.min(), y.max()], [y.min(), y.max()], "r--", label="Perfect prediction")
plt.xlabel("True range (m)")
plt.ylabel("Predicted range (m)")
plt.title("Neural network vs physics simulator")
plt.legend()
plt.savefig("predictions.png", dpi=150)
print("Saved predictions.png")