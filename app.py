import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="ATHAR EcoFeed",
    page_icon="🌴",
    layout="wide"
)

st.title("ATHAR EcoFeed | أثر")
st.subheader("Circular Agriculture — Al Dhafra")
st.write("Transforming agricultural waste into sustainable resources.")

st.warning(
    "Prototype: all initial figures are simulated. "
    "Feed suitability requires professional assessment."
)

st.sidebar.header("Resource Recovery Simulator")

waste = st.sidebar.number_input(
    "Agricultural residues (kg/month)",
    0, 100000, 5000, 100
)

recovery = st.sidebar.slider(
    "Potential recovery rate (%)",
    0, 100, 60
)

processing_cost = st.sidebar.number_input(
    "Processing and transport cost (AED/kg)",
    0.0, 10.0, 0.25, 0.05
)

resource_value = st.sidebar.number_input(
    "Assumed recovered resource value (AED/kg)",
    0.0, 10.0, 0.80, 0.05
)

recovered = waste * recovery / 100
remaining = waste - recovered
cost = recovered * processing_cost
value = recovered * resource_value
net_value = value - cost

a, b, c = st.columns(3)

a.metric(
    "Potential Waste Diversion",
    f"{recovered:,.0f} kg/month"
)

b.metric(
    "Annual Recovery Potential",
    f"{recovered * 12 / 100:,.1f}00 kg"
    if False else f"{recovered * 12:,.0f} kg"
)

c.metric(
    "Estimated Net Resource Value",
    f"AED {net_value:,.0f}/month"
)

st.header("Environmental Impact")

impact = pd.DataFrame({
    "Category": [
        "Potentially Recovered",
        "Remaining Residues"
    ],
    "Weight (kg)": [recovered, remaining]
})

fig = px.pie(
    impact,
    names="Category",
    values="Weight (kg)",
    hole=0.55,
    color_discrete_sequence=["#27864A", "#C9B58A"]
)

st.plotly_chart(fig, width="stretch")

st.header("Agricultural Resource Matching")

suppliers = pd.DataFrame({
    "Supplier": ["Demo Farm A", "Demo Farm B", "Demo Farm C"],
    "Material": ["Palm fronds", "Palm fronds", "Crop residues"],
    "Available (kg)": [1500, 2500, 1000],
    "Assessment": ["Pending", "Pending", "Pending"]
})

st.dataframe(suppliers, hide_index=True)

demand = st.number_input(
    "Requested material for assessment (kg)",
    0, 100000, 2000, 100
)

suppliers["Potential Allocation (kg)"] = 0
unmatched = demand

for i in suppliers.index:
    allocated = min(
        unmatched,
        suppliers.loc[i, "Available (kg)"]
    )
    suppliers.loc[i, "Potential Allocation (kg)"] = allocated
    unmatched -= allocated

st.metric(
    "Potential Matched Supply",
    f"{demand - unmatched:,} kg"
)

st.dataframe(suppliers, hide_index=True)

st.info(
    "Matching is for collection and professional "
    "assessment only, not approval for animal feeding."
)

st.header("Material Safety Screening")

contamination = st.checkbox(
    "Suspected chemical contamination"
)

mould = st.checkbox(
    "Visible mould or spoilage"
)

if contamination or mould:
    st.error("Flagged: isolate material for specialist assessment.")
else:
    st.warning(
        "Pending professional assessment. "
        "No feeding approval has been issued."
    )

st.header("Economic and Environmental Summary")

st.write(f"Potential annual waste diversion: {recovered * 12:,.0f} kg")
st.write(f"Estimated monthly processing cost: AED {cost:,.2f}")
st.write(f"Estimated monthly net resource value: AED {net_value:,.2f}")

st.caption(
    "Team ATHAR | Tatweer Hackathon 2026 | Environment Track"
)
