# Food Security Forecasting System

## Novel Thesis Contribution

**Multi-Task Learning for Integrated Food Security Prediction**

This thesis develops a unified framework combining remote sensing with economic indicators:

1. **Satellite Imagery Feature Engineering** - Derives vegetation indices (NDVI), crop health, and land use changes from satellite data

2. **Multi-Task Learning** - Jointly predicts food insecurity index, malnutrition rates, and household income to capture system dynamics

3. **Conflict-Climate-Food Nexus** - Explicitly models three-way interactions between climate shocks, civil unrest, and food insecurity

4. **Early Warning System** - Provides 6-month advance warnings for food crises enabling preventive interventions

## Key Research Questions

- Can satellite data improve food security forecasts vs traditional economic indicators alone?
- How do climate shocks vs conflict shocks differ in food security impacts?
- What intervention windows exist between early warning and crisis manifestation?

## Methodology

- **Data**: 200 regions, 240 months of satellite + economic + conflict data
- **Model**: Multi-task neural network with shared feature representations
- **Tasks**: Insecurity index, malnutrition rate, household income
- **Features**: NDVI, rainfall, crop yield, prices, conflict intensity, infrastructure
- **Evaluation**: MAE, R² across all tasks, lead-time analysis

## Expected Outcomes

- Accurate 6-month food security forecasts (R² > 0.80)
- Identification of vulnerable regions and populations
- Quantified climate vs conflict vs economic contributions
- Integration with WFP and FAO forecasting systems

## References

- Benson (2004): Improved Early Warning Systems for Global Food Security
- Devereux & Maxwell (2001): Food Security in Sub-Saharan Africa
- Barrett & Maxwell (2005): Food Aid After 50 Years