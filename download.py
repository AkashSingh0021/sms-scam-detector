from datasets import load_dataset

ds = load_dataset("Ridham115/indian-scam-sms-synthetic-audited", split="train")
ds.to_csv("data/indian_synth.csv")

print("Rows:", len(ds))
print("Columns:", ds.column_names)