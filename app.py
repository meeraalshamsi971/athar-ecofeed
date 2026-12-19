
import streamlit as st
import pandas as pd
import plotly.express as px
from math import radians, sin, cos, sqrt, asin

st.set_page_config(
    page_title="ATHAR EcoFeed",
    page_icon="🌴",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    max-width: 1400px;
}
[data-testid="stMetric"] {
    border: 1px solid #A8B9A8;
    border-radius: 12px;
    padding: 18px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌴 ATHAR EcoFeed | أثر")
st.subheader("From Agricultural Waste to Circular Value")
st.caption("Al Dhafra • United Arab Emirates • Tatweer 2026")

st.warning(
    "Demonstration prototype. Supplier records, prices and "
    "recovery assumptions are simulated. No material is "
    "approved for animal feeding without professional assessment."
)

locations = {
    "Mezaira'a": (23.13, 53.78),
    "Madinat Zayed": (23.65, 53.70),
    "Ghayathi": (23.84, 52.81)
}

suppliers = pd.DataFrame([
    {
        "Supplier": "Demo Supplier A",
        "Location": "Mezaira'a",
        "Material": "Palm fronds",
        "Available (kg)": 1500,
        "Handling cost": 0.20,
        "Safety": "Pending assessment"
    },
    {
        "Supplier": "Demo Supplier B",
        "Location": "Madinat Zayed",
        "Material": "Palm fronds",
        "Available (kg)": 2500,
        "Handling cost": 0.25,
        "Safety": "Pending assessment"
    },
    {
        "Supplier": "Demo Supplier C",
        "Location": "Ghayathi",
        "Material": "Crop residues",
        "Available (kg)": 1000,
        "Handling cost": 0.30,
        "Safety": "Pending assessment"
    },
    {
        "Supplier": "Demo Supplier D",
        "Location": "Mezaira'a",
        "Material": "Palm fronds",
        "Available (kg)": 800,
        "Handling cost": 0.15,
        "Safety": "Flagged"
    }
])

def distance_km(point1, point2):
    lat1, lon1 = map(radians, point1)
    lat2, lon2 = map(radians, point2)
    a = (
        sin((lat2-lat1)/2)**2
        + cos(lat1)*cos(lat2)
        * sin((lon2-lon1)/2)**2
    )
    return 6371 * 2 * asin(sqrt(min(1, a)))

st.sidebar.header("ATHAR EcoFeed")

page = st.sidebar.radio(
    "Navigation",
    [
        "Impact Dashboard",
        "Resource Map",
        "Smart Matching",
        "Safety Screening",
        "Impact Report"
    ]
)

st.sidebar.divider()
st.sidebar.header("Scenario Assumptions")

waste = st.sidebar.number_input(
    "Monthly agricultural residues (kg)",
    0, 100000, 5000, 100
)

recovery = st.sidebar.slider(
    "Potential recovery rate (%)",
    0, 100, 60
)

processing_cost = st.sidebar.number_input(
    "Variable recovery cost (AED/kg)",
    0.0, 20.0, 0.25, 0.05
)

resource_value = st.sidebar.number_input(
    "Assumed resource value (AED/kg)",
    0.0, 20.0, 0.80, 0.05
)

fixed_cost = st.sidebar.number_input(
    "Monthly fixed costs (AED)",
    0, 100000, 300, 50
)

recovered = waste * recovery / 100
remaining = waste - recovered
revenue = recovered * resource_value
total_cost = recovered * processing_cost + fixed_cost
net_value = revenue - total_cost

break_even = (
    total_cost / recovered if recovered > 0 else None
)

if page == "Impact Dashboard":

    st.header("Circular Agriculture Impact")

    a, b, c, d = st.columns(4)

    a.metric(
        "Monthly Recovery Potential",
        f"{recovered:,.0f} kg"
    )

    b.metric(
        "Annual Recovery Potential",
        f"{recovered * 12 / 1000:,.1f} tonnes"
    )

    c.metric(
        "Potential Monthly Net Value",
        f"AED {net_value:,.0f}"
    )

    d.metric(
        "Recovery Rate",
        f"{recovery}%"
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Material Recovery")

        impact = pd.DataFrame({
            "Category": [
                "Potentially recovered",
                "Remaining residues"
            ],
            "Weight": [recovered, remaining]
        })

        if waste > 0:
            fig = px.pie(
                impact,
                names="Category",
                values="Weight",
                hole=0.6,
                color_discrete_sequence=[
                    "#27864A", "#C9B58A"
                ]
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Enter a residue quantity.")

    with right:
        st.subheader("Economic Assessment")

        financial = pd.DataFrame({
            "Category": [
                "Potential resource value",
                "Estimated total cost",
                "Potential net value"
            ],
            "AED": [revenue, total_cost, net_value]
        })

        fig = px.bar(
            financial,
            x="Category",
            y="AED",
            color="Category",
            color_discrete_sequence=[
                "#27864A", "#C9B58A", "#496A81"
            ]
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Decision Support")

    if recovered == 0:
        st.info("No material recovery in this scenario.")
    elif net_value > 0:
        st.success(
            "Potentially economically viable under "
            "the selected assumptions."
        )
    else:
        st.warning(
            "Estimated costs meet or exceed resource value. "
            "Review recovery efficiency and costs."
        )

    if break_even is not None:
        st.write(
            f"Break-even resource value: "
            f"AED {break_even:.2f}/kg"
        )

    st.subheader("Recovery Scenario Comparison")

    scenarios = []

    for rate in [30, 60, 90]:
        quantity = waste * rate / 100
        estimated_net = (
            quantity * (resource_value-processing_cost)
            - fixed_cost
        )
        scenarios.append({
            "Scenario": f"{rate}% recovery",
            "Recovered (kg)": quantity,
            "Net value (AED)": estimated_net
        })

    scenario_df = pd.DataFrame(scenarios)

    st.dataframe(
        scenario_df,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "Scenario estimates are not measured environmental "
        "outcomes or guaranteed financial returns."
    )

elif page == "Resource Map":

    st.header("Al Dhafra Resource Network")

    st.info(
        "Approximate town-level coordinates are used for "
        "demonstration. These are not verified farm locations."
    )

    map_data = suppliers.copy()

    map_data["lat"] = map_data["Location"].map(
        lambda x: locations[x][0]
    )

    map_data["lon"] = map_data["Location"].map(
        lambda x: locations[x][1]
    )

    
    
    fig = px.scatter_map(
        map_data,
        lat="lat",
        lon="lon",
        size="Available (kg)",
        color="Safety",
        hover_name="Supplier",
        hover_data=["Location", "Material"],
        zoom=8,
        center={"lat": 23.50, "lon": 53.35},
        color_discrete_map={
            "Pending assessment": "#D4A017",
            "Flagged": "#DC3545"
        },
        height=500,
        map_style="open-street-map"
    )

    st.plotly_chart(fig, use_container_width=True)



    st.dataframe(
        suppliers,
        hide_index=True,
        use_container_width=True
    )

elif page == "Smart Matching":

    st.header("Intelligent Resource Matching")

    st.write(
        "Prioritise eligible materials for collection "
        "and professional assessment."
    )

    a, b = st.columns(2)

    with a:
        destination = st.selectbox(
            "Collection destination",
            list(locations.keys())
        )

        material = st.selectbox(
            "Required material",
            ["Palm fronds", "Crop residues"]
        )

    with b:
        demand = st.number_input(
            "Requested quantity (kg)",
            0, 100000, 2000, 100
        )

        transport_rate = st.number_input(
            "Assumed transport cost (AED/kg/km)",
            0.0, 1.0, 0.002,
            step=0.001,
            format="%.3f"
        )

    eligible = suppliers[
        (suppliers["Material"] == material)
        & (suppliers["Safety"] != "Flagged")
    ].copy()

    eligible["Distance (km)"] = eligible["Location"].map(
        lambda x: distance_km(
            locations[x],
            locations[destination]
        )
    )

    eligible["Estimated unit cost"] = (
        eligible["Handling cost"]
        + eligible["Distance (km)"] * transport_rate
    )

    eligible = eligible.sort_values(
        "Estimated unit cost"
    )

    remaining_demand = demand
    allocations = []

    for _, row in eligible.iterrows():

        allocated = min(
            remaining_demand,
            row["Available (kg)"]
        )

        if allocated > 0:
            allocations.append({
                "Supplier": row["Supplier"],
                "Location": row["Location"],
                "Distance (km)": round(
                    row["Distance (km)"], 1
                ),
                "Allocated (kg)": allocated,
                "Estimated cost (AED)": round(
                    allocated * row["Estimated unit cost"], 2
                ),
                "Safety": row["Safety"]
            })

        remaining_demand -= allocated

    result = pd.DataFrame(allocations)

    x, y, z = st.columns(3)

    x.metric(
        "Potential matched supply",
        f"{demand-remaining_demand:,} kg"
    )

    y.metric(
        "Unmatched demand",
        f"{remaining_demand:,} kg"
    )

    estimated_cost = (
        result["Estimated cost (AED)"].sum()
        if not result.empty else 0
    )

    z.metric(
        "Estimated collection cost",
        f"AED {estimated_cost:,.2f}"
    )

    if not result.empty:
        st.dataframe(
            result,
            hide_index=True,
            use_container_width=True
        )

        st.download_button(
            "Download collection plan",
            result.to_csv(index=False),
            "athar_collection_plan.csv",
            "text/csv"
        )
    else:
        st.info("No allocation generated.")

    if remaining_demand > 0:
        st.warning("Available eligible supply is insufficient.")

    st.caption(
        "Matching uses material type, safety flags and "
        "estimated collection cost. Distances are straight-line "
        "approximations, not actual road distances."
    )

    st.warning(
        "All matched materials remain pending professional "
        "assessment. Flagged materials are excluded."
    )

elif page == "Safety Screening":

    st.header("Material Safety Screening")

    st.write(
        "Preliminary screening before collection or assessment."
    )

    contamination = st.checkbox(
        "Suspected chemical contamination"
    )

    mould = st.checkbox(
        "Visible mould or spoilage"
    )

    foreign_material = st.checkbox(
        "Plastic, metal or other foreign material"
    )

    unknown_origin = st.checkbox(
        "Unknown material origin or treatment history"
    )

    if any([
        contamination,
        mould,
        foreign_material,
        unknown_origin
    ]):
        st.error(
            "FLAGGED: isolate the material and refer "
            "it for specialist assessment."
        )
    else:
        st.warning(
            "PENDING ASSESSMENT: no visible concerns "
            "reported, but suitability is not established."
        )

    st.info(
        "This screening is not a veterinary, laboratory "
        "or nutritional assessment and does not approve "
        "material for animal feeding."
    )

elif page == "Impact Report":

    st.header("Export Your Impact Assessment")

    report = pd.DataFrame({
        "Indicator": [
            "Monthly residues (kg)",
            "Assumed recovery rate (%)",
            "Potential monthly recovery (kg)",
            "Potential annual recovery (kg)",
            "Assumed variable cost (AED/kg)",
            "Assumed resource value (AED/kg)",
            "Monthly fixed costs (AED)",
            "Estimated monthly resource value (AED)",
            "Estimated monthly total cost (AED)",
            "Estimated monthly net value (AED)",
            "Estimated annual net value (AED)",
            "Data status"
        ],
        "Value": [
            waste,
            recovery,
            recovered,
            recovered * 12,
            processing_cost,
            resource_value,
            fixed_cost,
            revenue,
            total_cost,
            net_value,
            net_value * 12,
            "Simulated scenario"
        ]
    })

    st.dataframe(
        report,
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        "Download Impact Report (CSV)",
        report.to_csv(index=False),
        "ATHAR_EcoFeed_Impact_Report.csv",
        "text/csv"
    )

    st.caption(
        "All financial and recovery outputs depend on "
        "user-selected assumptions. Professional assessment "
        "and local validation are required before implementation."
    )

st.divider()

st.caption(
    "ATHAR | أثر — Tatweer Hackathon 2026 "
    "| Environment Track"
)

