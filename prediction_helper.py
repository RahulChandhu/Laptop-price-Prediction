import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor

# ==============================================================
# 🚀 TRAINING FUNCTION — Run this once to train & save everything
# ==============================================================

def train_and_save_model(data_path):
    """Train the RandomForest model and save it with scaler + columns."""
    df = pd.read_excel(data_path)

    # Split features and target
    X = df.drop("Price", axis=1)
    y = df["Price"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train RandomForest model
    model = RandomForestRegressor(random_state=42)
    model.fit(X_train_scaled, y_train)

    # ✅ Save model, scaler, and training column info
    joblib.dump(model, "laptop_price_model.joblib")
    joblib.dump(scaler, "scaler.joblib")
    joblib.dump(list(X.columns), "train_columns.joblib")

    print("✅ Model, scaler, and feature columns saved successfully!")


# ==============================================================
# ⚙️ PREDICTION HELPERS — Used by Streamlit app
# ==============================================================

MODEL_PATH = "laptop_price_model.joblib"
SCALER_PATH = "scaler.joblib"
COLUMNS_PATH = "train_columns.joblib"

def load_model():
    """Load the trained RandomForest model."""
    return joblib.load(MODEL_PATH)

def load_scaler():
    """Load the StandardScaler used during training."""
    return joblib.load(SCALER_PATH)

def preprocess_input(input_data: dict) -> np.ndarray:
    """Convert user input dict into scaled array matching training columns."""
    df = pd.DataFrame([input_data])

    # Load saved scaler & columns
    scaler = load_scaler()
    train_columns = joblib.load(COLUMNS_PATH)

    # Align columns (fill missing)
    df = df.reindex(columns=train_columns, fill_value=0)

    # Scale features
    arr = scaler.transform(df)
    return arr

def predict_price(input_data: dict) -> float:
    """Predict laptop price from user input."""
    model = load_model()
    processed_data = preprocess_input(input_data)
    price = model.predict(processed_data)
    return round(float(price[0]), 2)
