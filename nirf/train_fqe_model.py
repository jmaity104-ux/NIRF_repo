import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
import joblib

print("=== TRAINING FQE MODEL ===")

# ------------------------------------
# 1. Load your dataset
# ------------------------------------
df = pd.read_csv("fqe_dataset_1000 (1).csv")   # your file
print("Columns detected:", df.columns.tolist())

# ------------------------------------
# 2. Select Features & Target
# USE YOUR EXACT COLUMN NAMES
# ------------------------------------
FEATURES = [
    "Total_Faculty",
    "PhD_Faculty",
    "Exp_0_8",
    "Exp_8_15",
    "Exp_15_plus"
]

TARGET = "FQE"   # your dataset's target column

X = df[FEATURES]
y = df[TARGET]

# ------------------------------------
# 3. Train/Test Split
# ------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42
)

# ------------------------------------
# 4. Scaling
# ------------------------------------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ------------------------------------
# 5. Train the Model
# ------------------------------------
model = RandomForestRegressor(
    n_estimators=500,
    random_state=42,
    max_depth=12
)

model.fit(X_train_scaled, y_train)

# ------------------------------------
# 6. Save Model + Scaler
# ------------------------------------
joblib.dump(scaler, "scaler.pkl")
joblib.dump(model, "fqe_model.pkl")

print("\nTraining complete!")
print("Saved scaler.pkl and fqe_model.pkl")
