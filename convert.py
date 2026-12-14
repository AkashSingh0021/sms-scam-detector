import json, os
import pandas as pd

parts = []

if os.path.exists("data/my_messages.csv"):
    parts.append(pd.read_csv("data/my_messages.csv"))

with open("data/scam.json", encoding="utf-8") as f:
    old = pd.DataFrame(json.load(f)["rows"])
old["label"] = old["label"].map({0: "genuine", 1: "scam"})
parts.append(old)

syn = pd.read_csv("data/indian_synth.csv")
syn = syn[syn["language"].isin(["en", "hi", "hinglish"])]
syn["label"] = syn["label"].map({"safe": "genuine", "scam": "scam"})
parts.append(syn)

ind = pd.read_csv("data/scam_ham_india.csv")
print("India labels:", ind["label"].unique())
ind["label"] = ind["label"].map({"ham": "genuine", "scam": "scam"})
parts.append(ind)

df = pd.concat(parts, ignore_index=True)[["text", "label"]]
df = df.dropna().drop_duplicates(subset="text")
df.to_csv("data/messages.csv", index=False)

print("Total:", len(df))
print(df.label.value_counts())