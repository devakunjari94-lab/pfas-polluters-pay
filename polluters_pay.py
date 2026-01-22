import streamlit as st
import pandas as pd

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="PFAS Polluter-Pays Calculator",
    page_icon="https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Arup_logo.svg/256px-Arup_logo.svg.png",
    layout="wide"
)

# ======================
# HEADER LOGO
# ======================
st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Arup_logo.svg/256px-Arup_logo.svg.png", width=150)
st.title("PFAS Polluter-Pays Cost–Benefit Calculator")

st.markdown("""
Select treatment methods to estimate **PFAS cleanup costs**
under the **polluter-pays principle**.
Costs are separated into **water vs soil** and **removal vs destruction**.
""")

# ======================
# USER INPUTS
# ======================
st.header("Site Inputs")

site_name = st.text_input("Site name")

water_volume = st.number_input(
    "Water volume to treat (m³)",
    min_value=0.0,
    value=1_000_000.0
)

soil_mass = st.number_input(
    "Soil mass to treat (tonnes)",
    min_value=0.0,
    value=10_000.0
)

scenario = st.radio("Cost scenario:", ["Worst-case (high)", "Best-case (low)"])

# ======================
# WATER METHODS
# ======================
st.header("Water Treatment – Select Methods")
st.info("Select one or more methods. Costs are in £/m³ × water volume.")

water_methods = {
    "GAC": (0.02, 0.06, "Removal"),
    "Ion Exchange": (0.03, 0.08, "Removal"),
    "RO / NF": (0.05, 0.15, "Removal"),
    "Foam Fractionation": (0.01, 0.05, "Removal"),
    "Pump-and-Treat + Incineration": (0.10, 0.20, "Removal + Destruction"),
    "Oxyle Electrochemical": (0.001, 0.001, "Destruction")
}

water_removal = 0
water_destruction = 0

for method, (low, high, mtype) in water_methods.items():
    selected = st.checkbox(f"{method} ({mtype})", key=f"water_{method}")
    if selected:
        cost_per_m3 = high if scenario=="Worst-case (high)" else low
        total_cost = cost_per_m3 * water_volume
        st.write(f"→ {method} ({mtype}): £{total_cost:,.0f} "
                 f"({cost_per_m3} £/m³ × {water_volume:,} m³)")

        if "Removal" in mtype:
            water_removal += total_cost
        if "Destruction" in mtype:
            water_destruction += total_cost

# ======================
# SOIL METHODS
# ======================
st.header("Soil Treatment – Select Methods")
st.info("Select one or more methods. Costs are in £/tonne × soil mass.")

soil_methods = {
    "Excavate & Landfill / Incinerate": (50, 200, "Removal + Destruction"),
    "Soil Washing + SCWO": (8, 8, "Removal + Destruction"),
    "Thermal Desorption": (100, 500, "Destruction"),
    "In-Situ Stabilization": (20, 40, "Removal")
}

soil_removal = 0
soil_destruction = 0

for method, (low, high, mtype) in soil_methods.items():
    selected = st.checkbox(f"{method} ({mtype})", key=f"soil_{method}")
    if selected:
        cost_per_tonne = high if scenario=="Worst-case (high)" else low
        total_cost = cost_per_tonne * soil_mass
        st.write(f"→ {method} ({mtype}): £{total_cost:,.0f} "
                 f"({cost_per_tonne} £/t × {soil_mass:,} t)")

        if "Removal" in mtype:
            soil_removal += total_cost
        if "Destruction" in mtype:
            soil_destruction += total_cost

# ======================
# TOTALS
# ======================
st.header("Selected Method Cost Summary")

st.subheader("Water")
st.write(f"Removal: £{water_removal:,.0f}")
st.write(f"Destruction: £{water_destruction:,.0f}")

st.subheader("Soil")
st.write(f"Removal: £{soil_removal:,.0f}")
st.write(f"Destruction: £{soil_destruction:,.0f}")

grand_total = (
    water_removal +
    water_destruction +
    soil_removal +
    soil_destruction
)

st.subheader(f"Total Polluter-Pays Cost ({scenario})")
st.success(f"£{grand_total:,.0f}")
