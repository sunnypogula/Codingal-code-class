import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os 
import random
from pathlib import path 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    classification_report,
    ConfusionMatrixDisplay
)
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense, Input, Dropout
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

import joblib
import tensorflow as tf

np.random.seed(42)
random.seed(42)
tf.random.set_seed(42)

os.makedirs("outputs", exist_ok=True)

file_path = path(__file__).parent / "housing_data.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "housing_data.csv not found. "
        "Place it in the same folder as housing_ann.py"
    )

df = pd.read_csv(file_path)

print('Dataset loaded successfully!')
print("\nFirst 5 rows:")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nDataset Information:")
df.info()
print("\nStatistical Summary:")
print(df.describe())
print("\nMissing Values:")
print(df.isnull().sum())
target_column = "AboveMedianPrice"
if target_column not in df.column:
    raise ValueError(f"Target column '{target_column}'not found")
df = df.dropna(subset=[target_column])
y= df[target_column].astype(int)
x= df.drop(columns=[target_column])
if not all (pd.api.types.is_numneric_Dtype(x[col]) for cool in x.columns):
    raise ValueError(
        "the version expects numberic input features."
        "Categorical columns need encoding first."
    )
print("Input Features:")
print(x.columns.tolist())
print(("Output variables"))
print(target_column)
print("Target classes:")
print(y.value_counts())
if not set(y.unique()).issubset({0,1}):
    raise ValueError("Target must contain only 0 and 1.")
if y.numique() !=2:
    raise ValueError("Both target classes must be present.")
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)

imputer = SimpleImputer(strategy="median")
X_train = imputer.fit_transform(X_train)
X_test = imputer.transform(X_test)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("\nFeature scaling completed!")

model = Sequential()
model.add(Input(shape=(X_train.shape[1],)))
model.add(Dense(
    10,
    kernel_initializer="he_normal",
    activation="relu"
))
model.add(Dense(
    6,
    kernel_initializer="he_normal",
    activation="relu"
))
model.add(Dropout(0.2))
model.add(Dense(
    1,
    activation="sigmoid"
))
model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)
model.summary()
early_stop = EarlyStopping(
    monitor="val_loss",
    
patience=15,

restore_best_weights=True

)

reduce_lr = ReduceLROnPlateau(

monitor="val_loss",

factor=0.5,

patience=5,

min_lr=0.00001

)

model_history = model.fit(

X_train,

y_train,

validation_split=0.20,

batch_size=10,

epochs=100,

callbacks=[early_stop, reduce_lr],

verbose=1

)

plt.figure(figsize=(8, 5))

plt.plot(

model_history.history["loss"],

label="Training Loss"

)

plt.plot(

model_history.history["val_loss"],

label="Validation Loss"

)

plt.title("ANN Training and Validation Loss")

plt.xlabel("Epochs")

plt.ylabel("Loss")

plt.legend()

plt.grid(True)

plt.savefig("outputs/training_loss.png")

plt.show()

plt.figure(figsize=(8, 5))

plt.plot(

model_history.history["accuracy"],

label="Training Accuracy"

)

plt.plot(

model_history.history["val_accuracy"],

label="Validation Accuracy"

)

plt.title("ANN Training and Validation Accuracy")

plt.xlabel("Epochs")

plt.ylabel("Accuracy")

plt.legend()

plt.grid(True)

plt.savefig("outputs/training_accuracy.png")

plt.show()

Y_pred_probability = model.predict(X_test)

Y_pred = (Y_pred_probability >= 0.5).astype(int).flatten()

print("\nFirst 10 Predictions:")

print(Y_pred[:10])

print("\nFirst 10 Actual Values:")

print(y_test.iloc[:10].values)

accuracy = accuracy_score(y_test, Y_pred)

mae = mean_absolute_error(y_test, Y_pred)

mse = mean_squared_error(y_test, Y_pred)

rmse = np.sqrt(mse)
r2 = r2_score(y_test, Y_pred)

print(f"Accuracy: {accuracy:.4f}")

print(f"Accuracy Percentage: {accuracy * 100:.2f}%")

print(f"MAE: {mae:.4f}")

print(f"MSE: {mse:.4f}")

print(f"RMSE: {rmse:.4f}")

print(f"R2 Score: {r2:.4f}")

print(classification_report(y_test, Y_pred))

cm = confusion_matrix(y_test, Y_pred)

display = ConfusionMatrixDisplay(

confusion_matrix=cm,

display_labels=["Below Median", "Above Median"]

)

display.plot(cmap="Blues")

plt.title("Confusion Matrix")

plt.savefig("outputs/confusion_matrix.png")

plt.show()

plt.figure(figsize=(8, 5))

plt.scatter(

range(len(y_test)),

y_test.values,

label="Actual Values",

alpha=0.7

)

plt.scatter(

range(len(Y_pred)),

Y_pred,

label="Predicted Values",

alpha=0.7

)

plt.title("Actual vs Predicted Classes")

plt.xlabel("Test Data Samples")

plt.ylabel("Class (0 or 1)")

plt.legend()

plt.grid(True)

plt.savefig("outputs/actual_vs_predicted.png")

plt.show()

model.save("outputs/housing_ann_model.keras")

joblib.dump(scaler, "outputs/scaler.pkl")

joblib.dump(imputer, "outputs/imputer.pkl")

joblib.dump(

X.columns.tolist(),

"outputs/feature_columns.pkl"

)

print("\nModel and preprocessing objects saved successfully!")

new_house = X_test[:1]

new_prediction_probability = model.predict(new_house)[0][0]

new_prediction = 1 if new_prediction_probability >= 0.5 else 0

print(

"Probability of being above median:",

round(float(new_prediction_probability), 4)
)
if new_prediction == 1:
print("Prediction: Above Median Price")
else:
print("Prediction: Below or Equal to Median Price")