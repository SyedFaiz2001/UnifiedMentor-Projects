import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Tobacco & Mortality (2004–2015)", layout="wide")

DATA_DIR = Path(__file__).resolve().parents[1] / "notebooks"
y = pd.read_csv(DATA_DIR / "yearly_agg.csv")
y = y.sort_values("Year")

st.title("Tobacco Use & Mortality: Trends, Forecasts, Counterfactuals")

tab1, tab2, tab3 = st.tabs(["Trends", "Forecasts", "Counterfactual (What-if)"])

with tab1:
    st.subheader("All deaths vs Tobacco-attributable (history)")
    fig = px.line(y, x="Year", y=["All_Deaths", "Tobacco_Deaths"], markers=True)
    st.plotly_chart(fig, use_container_width=True)

    y["Tobacco_Share"] = y["Tobacco_Deaths"] / y["All_Deaths"]
    fig2 = px.line(y, x="Year", y="Tobacco_Share", markers=True, title="Tobacco share of total deaths")
    st.plotly_chart(fig2, use_container_width=True)

with tab2:
    st.subheader("Forecasts (SARIMAX)")
    try:
        f = pd.read_csv(DATA_DIR / "forecasts_sarimax.csv")
        fig3 = px.line(f, x="Year", y=["All_Deaths_Forecast", "Tobacco_Deaths_Forecast"], markers=True)
        st.plotly_chart(fig3, use_container_width=True)
    except FileNotFoundError:
        st.info("No SARIMAX forecast file found. Run notebooks/02_forecasting.ipynb first.")

with tab3:
    st.subheader("Counterfactual: Tobacco-free scenario")
    try:
        r = pd.read_csv(DATA_DIR / "counterfactual_results.csv")
        c1, c2 = st.columns(2)
        with c1:
            fig4 = px.line(r, x="Year", y=["Actual_All", "Counterfactual_All_TobaccoFree"], markers=True)
            fig4.update_layout(title="Actual vs Counterfactual (tobacco-free)")
            st.plotly_chart(fig4, use_container_width=True)
        with c2:
            fig5 = px.bar(r, x="Year", y="Estimated_Tobacco_Contribution",
                          title="Estimated Tobacco Contribution to All deaths (model-based)")
            st.plotly_chart(fig5, use_container_width=True)

        st.caption("Note: This counterfactual is estimated via time-series regression with autoregressive lags and should be interpreted cautiously.")
    except FileNotFoundError:
        st.info("No counterfactual file found. Run notebooks/03_causal_counterfactual.ipynb first.")
