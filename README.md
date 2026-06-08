# Food Security Forecasting System

**Multi-task learning combining satellite imagery with economic indicators for food insecurity prediction**

## Quick Start

```bash
python src/main.py
streamlit run streamlit_app.py
```

## Features

- **Satellite Integration**: NDVI vegetation indices from remote sensing
- **Multi-Task Learning**: Joint prediction of insecurity, malnutrition, income
- **Climate-Conflict-Food Nexus**: Models three-way system interactions
- **Early Warning**: 6-month advance forecasts for targeted interventions
- **Regional Analysis**: 200+ regions with individual vulnerability profiles

## Project Structure

```
├── src/
│   └── main.py                 # Forecasting system
├── streamlit_app.py            # Dashboard
├── thesis_outputs/
│   ├── evaluation_metrics.json
├── README.md
├── THESIS_IDEA.md
└── requirements.txt
```

## Methodology

1. **Data Integration**: Satellite + climate + economic + conflict data for 200 regions
2. **Feature Engineering**: NDVI, crop yield indicators, price signals, conflict metrics
3. **Multi-Task Model**: Shared encoder with task-specific decoders
4. **Validation**: Cross-region testing, lead-time analysis

## Key Metrics

- **MAE**: Prediction error for insecurity index
- **R² Score**: Variance explained
- **Lead Time**: Months of advance warning achievable
- **Regional Disparities**: Forecasting accuracy by development level

## Novel Contributions

✓ Multi-task learning for food security  
✓ Satellite imagery integration  
✓ Climate-conflict interaction modeling  
✓ Early warning system for humanitarian response