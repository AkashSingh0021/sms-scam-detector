import pandas as pd, joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report

df = pd.read_csv("data/messages.csv").dropna()

X_train, X_test, y_train, y_test = train_test_split(
    df.text, df.label, test_size=0.2, stratify=df.label, random_state=42)

model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
    LogisticRegression(max_iter=1000, class_weight="balanced"))
model.fit(X_train, y_train)

print(classification_report(y_test, model.predict(X_test)))

joblib.dump(model, "model.pkl")
print("Model save ho gaya: model.pkl")