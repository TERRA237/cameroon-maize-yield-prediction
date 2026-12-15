# Maize Yield Prediction for Farmer Cooperatives - Cameroon

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black) ![Automation](https://img.shields.io/badge/Automation-Farmer%20advice%20SMS-25D366)

Predicting maize yields across Cameroon's four agro-ecological zones, measuring yield gaps, and using the model to give each farmer personalised, costed advice.

> **Business question:** What drives maize yields, how much harvest can a cooperative expect this season, and which practice gives farmers the best return?

![Dashboard preview](reports/figures/dashboard_preview.png)

---

## Key Findings

- **Average yield is 2.74 t/ha**, about a third below each zone's potential. The **Sudano-Sahelian north has the largest gap (40%)**.
- **Improved seed** raises yield by about 27%. **Fall armyworm** attacks cut it by almost a fifth. Late planting steadily lowers yields.
- The gradient boosting model predicts the unseen **2025 season with R² = 0.90** and an average error of **0.25 t/ha**, better than linear regression (R² 0.86).
- **Best return per hectare** (illustrative prices): +50 kg fertiliser ≈ **+69,000 XAF**, improved seed ≈ **+53,000 XAF**, planting on time ≈ **+28,000 XAF** at no cost.

![Yield drivers](reports/figures/yield_drivers.png)

![Model](reports/figures/model.png)

## What's Inside

| Folder | Contents |
|--------|----------|
| `notebooks/` | `crop_yield_prediction.ipynb`: yield gaps, drivers, linear vs gradient boosting, season hold-out, practice ROI simulation |
| `sql/` | Schema and 5 queries: yield gap by zone, YoY change, seed × fertiliser bands, armyworm impact, what top-10% plots do differently |
| `powerbi/` | Data model, DAX measures and page layout |
| `automation/` | `farmer_advice.py`: expected yield and the single most valuable tip for each plot, as a bilingual SMS |
| `src/` | `make_data.py` (simulator), `yield_model.joblib` (trained model) and `viz.py` |

## Recommendations

1. Supply fertiliser and certified improved seed before the first rains.
2. Encourage planting within a week of the first good rains. It costs nothing.
3. Scout for fall armyworm early.
4. Focus extension visits on the Sudano-Sahelian zone.

## Automation

```bash
python automation/farmer_advice.py --year 2025
```

Writes `output/farmer_advice_2025.csv` with one SMS per plot, for example:

```
Plot P00001: expected 2.31 t/ha. Tip: Use certified improved seed / Utilisez des semences ameliorees certifiees (+71,200 XAF/ha).
```

## How to Run

```bash
git clone https://github.com/TERRA237/cameroon-crop-yield-prediction.git
cd cameroon-crop-yield-prediction
pip install -r requirements.txt
python src/make_data.py
jupyter notebook notebooks/crop_yield_prediction.ipynb
```

## About the Data

The data is **simulated**: 3,000 plot records from 2022 to 2025. Zones, rainfall and yield levels follow public agronomic descriptions of Cameroon. Prices used in the return calculation are illustrative assumptions you can replace with local prices.

## Author

**Mbur Terence L.** - Data Analyst / Data Scientist | Python, Power BI, SQL | Applied AI & Automation
[GitHub @TERRA237](https://github.com/TERRA237)
