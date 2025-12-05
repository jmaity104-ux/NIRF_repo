import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import numpy as np

print("=== TRAINING FQE MODEL (2000-row realistic dataset) ===")

# ------------------------------------
# 1. Load dataset
# ------------------------------------
# Make sure this filename matches the downloaded file
df = pd.read_csv("fqe_dataset_2000_realistic.csv")
print("Columns detected:", df.columns.tolist())

# ------------------------------------
# 2. Features & Target
# ------------------------------------
FEATURES = [
    "Total_Faculty",
    "PhD_Faculty",
    "Exp_0_8",
    "Exp_8_15",
    "Exp_15_plus"
]

TARGET = "FQE"

X = df[FEATURES]
y = df[TARGET]

# ------------------------------------
# 3. Train/Test Split
# ------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42
)

# ------------------------------------
# 4. Train RandomForest (no scaler needed)
# ------------------------------------
model = RandomForestRegressor(
    n_estimators=600,
    max_depth=18,
    random_state=42,
    min_samples_leaf=2,
    n_jobs=-1
)

model.fit(X_train, y_train)

# ------------------------------------
# 5. Evaluate
# ------------------------------------
y_pred = model.predict(X_test)

# your sklearn is old, so NO squared=False
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)

cv_scores = cross_val_score(
    model, X, y, cv=5, scoring="r2"
)

print("\n=== MODEL PERFORMANCE ===")
print(f"RMSE: {rmse:.3f}")
print(f"R2 (test): {r2:.3f}")
print(f"CV Mean R2: {np.mean(cv_scores):.3f}")
print(f"CV Std R2: {np.std(cv_scores):.3f}")

# ------------------------------------
# 6. Save model
# ------------------------------------
joblib.dump(model, "fqe_model.pkl")
print("\nModel saved as fqe_model.pkl")
