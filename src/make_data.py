"""Generate simulated maize plot records for farmer cooperatives across Cameroon.

Synthetic data only. Agro-ecological zones, rainfall ranges and yield levels
follow public agronomic descriptions of Cameroon; effects of fertiliser,
improved seed, planting date, dry spells and fall armyworm are stylised.
"""
import pathlib
import numpy as np
import pandas as pd

rng = np.random.default_rng(2027)
OUT = pathlib.Path(__file__).resolve().parents[1] / "data"
OUT.mkdir(exist_ok=True)

zones = pd.DataFrame({
    "zone": ["Sudano-Sahelian", "High Guinea savanna", "Western highlands", "Humid forest (bimodal)"],
    "regions": ["Nord, Extreme-Nord", "Adamaoua", "Ouest, Nord-Ouest", "Centre, Sud, Est"],
    "rain_mean_mm": [750, 1300, 1600, 1500],
    "potential_t_ha": [3.2, 4.5, 5.0, 4.0],
})
n = 3000
z = rng.choice(len(zones), n, p=[.28, .17, .33, .22])
zz = zones.iloc[z].reset_index(drop=True)
year = rng.choice([2022, 2023, 2024, 2025], n)
year_shock = {2022: 1.0, 2023: 0.88, 2024: 1.05, 2025: 0.95}       # 2023 short rains
rain = np.round(zz.rain_mean_mm * rng.normal(1, 0.18, n) * np.vectorize(year_shock.get)(year))
dry_spell_days = np.clip(np.round(rng.gamma(2, 5, n) * (zz.rain_mean_mm < 1000) + rng.gamma(1.5, 3, n)), 0, 45)
fert = np.round(np.clip(rng.gamma(2, 35, n), 0, 300))
improved_seed = (rng.random(n) < 0.42).astype(int)
plant_delay = np.clip(np.round(rng.normal(8, 9, n)), -10, 40)          # days after the first effective rain
soil = rng.choice(["Ferralitic", "Volcanic", "Sandy", "Clay-loam"], n, p=[.4, .2, .2, .2])
soil_f = pd.Series(soil).map({"Ferralitic": 0.9, "Volcanic": 1.15, "Sandy": 0.8, "Clay-loam": 1.05}).values
fall_armyworm = (rng.random(n) < 0.25).astype(int)
extension_visits = rng.poisson(1.3, n)
area = np.round(rng.gamma(2, 0.6, n).clip(0.2, 6), 2)

water = np.clip(rain / zz.rain_mean_mm, 0.5, 1.3) ** 0.9 * (1 - 0.009 * dry_spell_days)
nutrient = 0.45 + 0.55 * (1 - np.exp(-fert / 90))                     # diminishing returns
yield_t = (zz.potential_t_ha * water * nutrient * soil_f * (1 + 0.22 * improved_seed) * (1 - 0.006 * np.clip(plant_delay, 0, None))
           * (1 - 0.18 * fall_armyworm) * (1 + 0.04 * np.minimum(extension_visits, 4)) * rng.normal(1, 0.1, n))
plots = pd.DataFrame({
    "plot_id": [f"P{i:05d}" for i in range(n)], "year": year, "zone": zz.zone, "soil_type": soil, "area_ha": area,
    "rainfall_mm": rain.astype(int), "dry_spell_days": dry_spell_days.astype(int), "fertiliser_kg_ha": fert.astype(int),
    "improved_seed": improved_seed, "planting_delay_days": plant_delay.astype(int), "fall_armyworm": fall_armyworm,
    "extension_visits": extension_visits, "yield_t_ha": np.round(np.clip(yield_t, 0.2, None), 2),
})
zones.to_csv(OUT / "zones.csv", index=False)
plots.to_csv(OUT / "plots.csv", index=False)
assert plots.yield_t_ha.between(0.2, 9).all()
print(f"plots {len(plots)}, mean yield {plots.yield_t_ha.mean():.2f} t/ha")
