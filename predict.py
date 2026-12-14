import joblib

model = joblib.load("model.pkl")
i = list(model.classes_).index("scam")

while True:
    msg = input("\nMessage likho (band karne ke liye q): ")
    if msg.lower() == "q":
        break
    p = model.predict_proba([msg])[0][i]
    result = "SCAM" if p >= 0.7 else "SUSPICIOUS" if p >= 0.4 else "SAFE"
    print(f"{result}  (scam score: {p:.0%})")