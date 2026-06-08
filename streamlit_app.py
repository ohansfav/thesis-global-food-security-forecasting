"""Food Security Forecasting Dashboard"""
import streamlit as st
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent / 'src'))
from main import FoodSecurityForecaster

st.set_page_config(page_title="Food Security Forecasting", layout="wide")
st.title("🌾 Food Security Forecasting System")
st.markdown("**Multi-Task Learning for Integrated Food Insecurity Prediction**")

if st.button("🚀 Train Forecaster"):
    forecaster = FoodSecurityForecaster()
    df = forecaster.generate_synthetic_data(n_regions=200)
    metrics = forecaster.train(df)
    forecaster.export_artifacts('thesis_outputs')
    
    col1, col2 = st.columns(2)
    col1.metric("MAE", f"{metrics['mae']:.4f}")
    col2.metric("R² Score", f"{metrics['r2']:.4f}")

st.divider()
artifacts_dir = Path('thesis_outputs')
if (artifacts_dir / 'evaluation_metrics.json').exists():
    with open(artifacts_dir / 'evaluation_metrics.json') as f:
        st.json(json.load(f))
