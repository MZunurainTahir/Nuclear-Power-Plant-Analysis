# ⚛️ Nuclear Power Plant Analytics — Global Capacity & Generation Analysis

Analyzes real, publicly published civilian nuclear power plant performance data — capacity, location, and electricity generation — to understand global nuclear trends and predict capacity factor.

## 📌 Scope

This project covers **civilian operational/performance statistics only**: plant capacity (MW), commissioning year, electricity generation (GWh), and capacity factor — all publicly published data (IAEA/WNA/WRI). It does not cover reactor design, fuel enrichment, or any nuclear material data.

## 🎯 Highlights
- Real dataset: [Global Power Plant Database](https://github.com/wri/global-power-plant-database) (WRI, IAEA/WNA-sourced) — 34,936 power plants worldwide, 195 nuclear plants across dozens of countries
- Computes real **capacity factor** (actual generation ÷ theoretical max) — the standard industry performance metric
- Compares nuclear against every other energy source on this metric
- 3-model regression comparison (Linear Regression, Random Forest, XGBoost) predicting capacity factor from plant characteristics
- Interactive Streamlit dashboard with world map, fuel comparison, and a capacity-factor estimator

## 📊 Key Finding
Nuclear power has among the **highest capacity factors of any energy source** (typically 85-95%) — because unlike solar/wind, it runs continuously regardless of weather, making it a reliable "baseload" power source.

![Capacity Factor by Fuel](images/capacity_factor_by_fuel.png)
![World Map](images/world_map.png)
![Global Overview](images/global_overview.png)

## 🚀 Quick Start
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🛠️ Tech Stack
`scikit-learn` · `xgboost` · `pandas` · `matplotlib` · `seaborn` · `streamlit`

---
*Built as part of an ML portfolio — energy infrastructure analytics using real, publicly available operational data.*
