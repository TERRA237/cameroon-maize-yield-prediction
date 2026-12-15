# Power BI Dashboard - Maize Yield Monitoring

Import `data/plots.csv` and `data/zones.csv`. To include model forecasts and advice, add the output of `automation/farmer_advice.py`.

## Data model

| Table | Type | Key |
|-------|------|-----|
| `Plots` | Fact | `plot_id` |
| `Zones` | Dimension | `zone` (1-to-many) |
| `Advice` | Dimension | `plot_id` (1-to-1, optional) |

## DAX measures

```dax
Plots Count = COUNTROWS ( Plots )

Avg Yield (t/ha) = AVERAGE ( Plots[yield_t_ha] )

Production (t) = SUMX ( Plots, Plots[yield_t_ha] * Plots[area_ha] )

Yield Gap % =
DIVIDE ( AVERAGE ( Zones[potential_t_ha] ) - [Avg Yield (t/ha)], AVERAGE ( Zones[potential_t_ha] ) )

Improved Seed Uplift % =
DIVIDE (
    CALCULATE ( [Avg Yield (t/ha)], Plots[improved_seed] = 1 ),
    CALCULATE ( [Avg Yield (t/ha)], Plots[improved_seed] = 0 ) ) - 1

Armyworm Loss % =
1 - DIVIDE (
    CALCULATE ( [Avg Yield (t/ha)], Plots[fall_armyworm] = 1 ),
    CALCULATE ( [Avg Yield (t/ha)], Plots[fall_armyworm] = 0 ) )

Avg Yield LY = CALCULATE ( [Avg Yield (t/ha)], Plots[year] = MAX ( Plots[year] ) - 1 )
```

## Report pages

1. **Overview:** KPI cards (Avg Yield, Production, Yield Gap %, Improved Seed Uplift %), yield by year and zone.
2. **Drivers:** yield vs fertiliser (scatter with trend), seed and armyworm comparisons, planting-delay bands.
3. **Zones:** a map of zones coloured by yield gap, with rainfall and dry-spell context.
4. **Advice:** the plot-level forecast table, with filters for zone and best advice.

See `reports/figures/dashboard_preview.png` for the layout.
