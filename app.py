import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

st.set_page_config(page_title="Nuclear Power Plant Analytics", page_icon="⚛️", layout="wide")

@st.cache_resource
def load_artifacts():
    model = joblib.load('models/capacity_factor_model.pkl')
    feature_names = joblib.load('models/feature_names.pkl')
    return model, feature_names

@st.cache_data
def load_data():
    df = pd.read_csv('data/global_power_plant_database.csv', low_memory=False)
    return df

st.title("⚛️ Nuclear Power Plant Analytics")
st.caption("Global civilian nuclear power performance analysis — real IAEA/WRI operational data (195 plants worldwide)")
st.info("📌 Scope: this dashboard covers publicly published plant capacity, location, and electricity generation statistics only — civilian operational/performance data, not reactor design or material data.")

model, feature_names = load_artifacts()
df = load_data()
nuclear = df[df['primary_fuel'] == 'Nuclear'].copy()

tab1, tab2, tab3 = st.tabs(["🌍 Global Overview", "🔮 Capacity Factor Estimator", "📊 Fuel Comparison"])

with tab1:
    col1, col2, col3 = st.columns(3)
    col1.metric("Nuclear Plants Worldwide", len(nuclear))
    col2.metric("Countries with Nuclear Power", nuclear['country_long'].nunique())
    col3.metric("Total Nuclear Capacity", f"{nuclear['capacity_mw'].sum()/1000:,.0f} GW")

    st.image('images/world_map.png', use_container_width=True)
    st.image('images/global_overview.png', use_container_width=True)

with tab2:
    st.subheader("Estimate a plant's capacity factor")
    st.caption("Capacity factor = actual electricity generated ÷ theoretical maximum (24/7 at full output)")

    col1, col2 = st.columns(2)
    capacity_mw = col1.slider("Plant Capacity (MW)", 20, 8500, 1000)
    plant_age = col2.slider("Plant Age (years)", 0, 60, 20)

    col3, col4 = st.columns(2)
    latitude = col3.slider("Latitude", -60.0, 70.0, 40.0)
    longitude = col4.slider("Longitude", -180.0, 180.0, 0.0)

    fuel_type = st.selectbox("Fuel Type", ["Nuclear", "Coal", "Gas", "Hydro", "Solar", "Wind", "Oil"])

    if st.button("🔮 Estimate Capacity Factor", type="primary"):
        row = {col: 0 for col in feature_names}
        row.update({'capacity_mw': capacity_mw, 'plant_age': plant_age, 'latitude': latitude, 'longitude': longitude})
        fuel_col = f'fuel_{fuel_type}'
        if fuel_col in row:
            row[fuel_col] = 1

        input_df = pd.DataFrame([row])[feature_names]
        pred = np.clip(model.predict(input_df)[0], 0, 100)

        st.divider()
        st.success(f"### Estimated Capacity Factor: **{pred:.1f}%**")
        if fuel_type == "Nuclear":
            st.caption("💡 Nuclear plants typically achieve 85-95% capacity factor in practice — among the highest of any energy source, since they run continuously as 'baseload' power.")

with tab3:
    st.subheader("Capacity Factor Comparison Across Energy Sources")
    st.image('images/capacity_factor_by_fuel.png', use_container_width=True)
    st.image('images/feature_importance.png', use_container_width=True)

    st.subheader("Top Nuclear-Generating Countries")
    top_countries = nuclear.groupby('country_long')['capacity_mw'].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_countries)

st.sidebar.header("About")
st.sidebar.info(
    "Analysis of the real Global Power Plant Database (WRI, built on IAEA/WNA data) — "
    "34,936 power plants worldwide including 195 nuclear plants. Models civilian plant "
    "capacity factor (a standard public performance metric) from capacity, age, location, "
    "and fuel type."
)
