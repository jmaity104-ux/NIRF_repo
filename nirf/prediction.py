import pandas as pd
import joblib

print("=== FQE PREDICTOR ===")

# ---------------------------
# Load model + scaler
# ---------------------------
scaler = joblib.load("scaler.pkl")
model = joblib.load("fqe_model.pkl")

# ---------------------------
# User Input
# ---------------------------
total_faculty = int(input("Total Faculty: "))
phd = int(input("Faculty with PhD: "))
f1 = int(input("0–8 yrs Faculty: "))
f2 = int(input("8–15 yrs Faculty: "))
f3 = int(input("15+ yrs Faculty: "))

# ---------------------------
# ML Prediction Input Format
# ---------------------------
data = pd.DataFrame([{
    "Total_Faculty": total_faculty,
    "PhD_Faculty": phd,
    "Exp_0_8": f1,
    "Exp_8_15": f2,
    "Exp_15_plus": f3
}])

# ---------------------------
# Scale & Predict
# ---------------------------
data_scaled = scaler.transform(data)
predicted_fqe = model.predict(data_scaled)[0]

print("\n==============================")
print(f"Predicted FQE (ML Model): {predicted_fqe:.3f} / 20")
print("==============================")
