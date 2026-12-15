"""Personalised yield forecast and advice for each plot.

For every plot in the input file, predicts the expected yield, tests three
practice changes with the model, and writes the single most valuable piece of
advice as a short bilingual SMS.

Usage:
    python automation/farmer_advice.py [--input data/plots.csv] [--year 2025]
"""
import argparse
import pathlib

import joblib
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAIZE_XAF_KG, FERT_XAF_KG, SEED_EXTRA_XAF_HA = 200, 500, 15_000   # illustrative prices


def features(plots: pd.DataFrame, columns: list) -> pd.DataFrame:
    X = pd.get_dummies(plots.drop(columns=["plot_id", "yield_t_ha", "year", "area_ha"], errors="ignore"),
                       columns=["zone", "soil_type"], dtype=int)
    return X.reindex(columns=columns, fill_value=0)


def advise(plots: pd.DataFrame, bundle: dict) -> pd.DataFrame:
    m, X = bundle["model"], features(plots, bundle["columns"])
    base = m.predict(X)
    options = {}
    s = X.copy(); s["planting_delay_days"] = s.planting_delay_days.clip(upper=0)
    options["Plant within a week of the first good rains / Semez des les premieres bonnes pluies"] = (m.predict(s) - base) * 1000 * MAIZE_XAF_KG
    s = X.copy(); s["improved_seed"] = 1
    options["Use certified improved seed / Utilisez des semences ameliorees certifiees"] = np.where(X.improved_seed == 0, (m.predict(s) - base) * 1000 * MAIZE_XAF_KG - SEED_EXTRA_XAF_HA, 0)
    s = X.copy(); s["fertiliser_kg_ha"] = (s.fertiliser_kg_ha + 50).clip(upper=300)
    options["Add one bag (50 kg) of fertiliser per ha / Ajoutez un sac d'engrais par ha"] = (m.predict(s) - base) * 1000 * MAIZE_XAF_KG - 50 * FERT_XAF_KG
    gains = pd.DataFrame(options, index=plots.index)
    out = plots[["plot_id", "zone", "area_ha"]].copy()
    out["expected_t_ha"] = base.round(2)
    out["best_advice"] = gains.idxmax(axis=1)
    out["extra_xaf_per_ha"] = gains.max(axis=1).round(-2)
    out["sms"] = out.apply(lambda r: f"Plot {r.plot_id}: expected {r.expected_t_ha} t/ha. Tip: {r.best_advice} (+{r.extra_xaf_per_ha:,.0f} XAF/ha)."
                           if r.extra_xaf_per_ha > 0 else f"Plot {r.plot_id}: expected {r.expected_t_ha} t/ha. Keep up your current practices.", axis=1)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=str(ROOT / "data" / "plots.csv"))
    ap.add_argument("--year", type=int, default=2025)
    args = ap.parse_args()
    plots = pd.read_csv(args.input)
    plots = plots[plots.year == args.year] if "year" in plots else plots
    res = advise(plots.reset_index(drop=True), joblib.load(ROOT / "src" / "yield_model.joblib"))
    out = ROOT / "output" / f"farmer_advice_{args.year}.csv"
    out.parent.mkdir(exist_ok=True)
    res.to_csv(out, index=False)
    print(f"{len(res)} plots advised -> {out.name}\n")
    print(res.best_advice.value_counts().to_string(), "\n")
    print(res.sms.iloc[0])
    assert res.expected_t_ha.gt(0).all()
