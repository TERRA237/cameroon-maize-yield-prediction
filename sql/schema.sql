-- Crop monitoring schema (SQLite / PostgreSQL compatible)

CREATE TABLE zones (
    zone           TEXT PRIMARY KEY,
    regions        TEXT NOT NULL,
    rain_mean_mm   INTEGER NOT NULL,
    potential_t_ha NUMERIC NOT NULL
);

CREATE TABLE plots (
    plot_id             TEXT PRIMARY KEY,
    year                INTEGER NOT NULL,
    zone                TEXT NOT NULL REFERENCES zones(zone),
    soil_type           TEXT NOT NULL,
    area_ha             NUMERIC NOT NULL,
    rainfall_mm         INTEGER,
    dry_spell_days      INTEGER,
    fertiliser_kg_ha    INTEGER,
    improved_seed       INTEGER CHECK (improved_seed IN (0, 1)),
    planting_delay_days INTEGER,
    fall_armyworm       INTEGER CHECK (fall_armyworm IN (0, 1)),
    extension_visits    INTEGER,
    yield_t_ha          NUMERIC NOT NULL CHECK (yield_t_ha > 0)
);

CREATE INDEX idx_plots_zone_year ON plots (zone, year);
