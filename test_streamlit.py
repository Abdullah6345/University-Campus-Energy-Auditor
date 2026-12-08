
import streamlit as st

st.title("University Energy Auditor")

st.subheader("Campus Electricity Monitoring")

building = st.selectbox(
    "Select Building",
    ["Engineering Block", "Computer Lab", "Library", "Hostel"]
)

units = st.slider("Daily Electricity Units", 0, 1000, 300)

st.write("Selected Building:", building)
st.write("Daily Electricity Consumption:", units, "kWh")

st.success("Streamlit is working successfully!")