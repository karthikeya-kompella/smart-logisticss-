# Smart Logistics Tracker

A Django web app for tracking shipments: enter a tracking ID and see the
package's status, destination and the reason behind a delay. A scikit-learn
model trained on a Kaggle smart-logistics dataset learns which shipments are
likely to be delayed.

---

## How it works

```
Kaggle CSV ──► import_kaggle.py ──► SQLite (Package rows)
     │
     └──────► train_model.py ──► logistics_model.pkl (Random Forest)

Browser ──► /                       tracking page (HTML + JS)
        ──► /api/track/<id>/        JSON: status, destination, delay reason
```

- **`import_kaggle.py`** reads the dataset and creates one `Package` per row,
  with a tracking ID like `TRK-<Asset_ID>-<row>`, its shipment status and the
  logged delay reason.
- **`train_model.py`** one-hot encodes `Asset_ID` and `Logistics_Delay_Reason`
  and trains a `RandomForestClassifier` (100 trees) to predict
  `Shipment_Status == "Delayed"`, saved with joblib.
- **`tracker/views.py`** loads the model at startup and serves the tracking page
  and the JSON API.

## Tech stack

| Layer | Technology |
|---|---|
| Web | Django 5, vanilla JavaScript, CSS |
| Database | SQLite |
| ML | scikit-learn (Random Forest), pandas, joblib |
| Data | Kaggle smart-logistics supply-chain dataset (CSV) |

## Running locally

```bash
git clone https://github.com/karthikeya-kompella/smart-logisticss-.git
cd smart-logisticss-
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
```

Put the Kaggle CSV in the project root, then:

```bash
python import_kaggle.py   # load packages into the database
python train_model.py     # (optional) retrain logistics_model.pkl
python manage.py runserver
```

Open http://127.0.0.1:8000 and search for a tracking ID such as `TRK-<asset id>-0`.

## API

```
GET /api/track/<tracking_id>/
→ { "tracking_id", "status", "destination", "risk", "reason" }
```

## Known limitations / next steps

- The API returns a fixed `risk` value; the trained model is loaded but its
  prediction is not yet used in the response.
- `import_kaggle.py` still sets `delay_probability`, a field removed in
  migration `0002`, so that key needs to be dropped before importing.
- `SECRET_KEY` and `DEBUG = True` are development settings; move them to
  environment variables before deploying.
- The model uses only two features; distance, carrier, weather or time of
  day would make delay prediction more meaningful.

## Author

**Karthikeya Kompella** — [GitHub](https://github.com/karthikeya-kompella) ·
[LinkedIn](https://www.linkedin.com/in/karthikeyakompella/)
