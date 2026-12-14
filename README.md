# SMS Scam & Phishing Link Detector

Paste an SMS message and get a verdict (**Safe**, **Suspicious** or **Scam**), a scam score and warnings about any links in it. Works with English and Hinglish messages, with limited accuracy on Hinglish.

**Live demo:** https://sms-scam-detector-psi.vercel.app/

## How it works

1. A TF-IDF (character 3–5 grams) + Logistic Regression model scores the message text.
2. Rule-based checks inspect each link for an IP address as the domain, an `@` sign, URL shorteners, unusual domains and missing HTTPS. Links are never opened.
3. One link warning raises the score to at least 50, two or more to at least 75.
4. Score 70 or above is **Scam**, 40–69 is **Suspicious**, below 40 is **Safe**.

## Tech stack

Python, scikit-learn, FastAPI, HTML/CSS/JavaScript, Vercel

## Results

Trained on 6,010 messages with an 80/20 split (1,202 test messages). These scores are for the text model only, without the link rules.

| Class   | Precision | Recall | F1   |
|---------|-----------|--------|------|
| Genuine | 0.99      | 0.95   | 0.97 |
| Scam    | 0.81      | 0.96   | 0.88 |

Accuracy: 0.95

## Limitations

- Some genuine messages, such as bank debit alerts and delivery updates, are flagged as scams.
- Most training data is English, and part of it is synthetic (AI-generated), so real-world performance is likely to differ.
- Link checks are simple rules and will miss many phishing links.
- This is a learning project. Do not rely on it for security decisions.

## API

`POST /check`

```json
{ "text": "KYC expire ho gaya: http://sbi-kyc-update.xyz" }
```

Response:

```json
{ "result": "SCAM", "score": 75, "reasons": ["Ajeeb domain", "HTTPS nahi hai"] }
```

## Run locally

```bash
git clone https://github.com/AkashSingh0021/sms-scam-detector.git
cd sms-scam-detector
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app:app --reload
```

Open http://127.0.0.1:8000

## Retrain the model

The datasets are not included in this repository.

1. `pip install pandas datasets`
2. Run `python download.py` to get the synthetic Indian dataset.
3. Download the other two datasets into `data/` as `scam.json` and `scam_ham_india.csv`.
4. Run `python convert.py`, then `python train.py`.

## Datasets

- [Hinglish & English Financial Scam Text Dataset](https://huggingface.co/bolewara/hinglish-scam-text-dataset) (includes data from the UCI SMS Spam Collection)
- [Indian Scam SMS, synthetic and audited](https://huggingface.co/datasets/Ridham115/indian-scam-sms-synthetic-audited)
- [Scam/Ham India](https://huggingface.co/datasets/carnageiron/scam-ham-india)

## Project structure

```
app.py               FastAPI backend
link_check.py        Link rules
train.py             Model training
convert.py           Data preparation
download.py          Dataset download
predict.py           Command-line testing
model.pkl            Trained model
frontend/index.html  Web page
```

## Author

Akash Singh ([GitHub](https://github.com/AkashSingh0021))
