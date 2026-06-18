import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="PostureEvolve AI", layout="wide")

# Header
st.title("🛡️ PostureEvolve AI")
st.subheader("Cybersecurity Evolution & Risk Posture Simulator")

st.markdown("""
This dashboard simulates threat intelligence ingestion, vulnerability posture analysis, and defensive hardening recommendations.
It is designed for **security awareness, risk visualization, and compliance tracking**.
""")

# Sidebar controls
st.sidebar.header("Control Panel")

systems = st.sidebar.slider("Number of Assets", 5, 100, 20)
threat_level = st.sidebar.selectbox("Simulated Threat Level", ["Low", "Medium", "High", "Critical"])
auto_hardening = st.sidebar.checkbox("Enable Auto-Hardening Recommendations", value=True)

# Simulated data
np.random.seed(42)
data = {
    "Asset": [f"Endpoint-{i}" for i in range(1, systems + 1)],
    "Vulnerabilities": np.random.randint(0, 20, systems),
    "Exposure Score": np.random.randint(1, 100, systems),
    "Patch Status (%)": np.random.randint(40, 100, systems)
}

df = pd.DataFrame(data)

# Risk scoring logic
df["Risk Score"] = (
    df["Vulnerabilities"] * 2 +
    (100 - df["Patch Status (%)"]) +
    df["Exposure Score"] * 0.5
).round(2)

# Risk classification
def classify(r):
    if r < 50:
        return "Low"
    elif r < 100:
        return "Medium"
    elif r < 150:
        return "High"
    return "Critical"

df["Risk Level"] = df["Risk Score"].apply(classify)

# Layout
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Assets Monitored", systems)
    st.metric("Threat Simulation Level", threat_level)

with col2:
    st.metric("High/Critical Assets", int((df["Risk Level"].isin(["High", "Critical"])).sum()))
    st.metric("Avg Risk Score", round(df["Risk Score"].mean(), 2))

st.divider()

# Data table
st.subheader("📊 Security Posture Overview")
st.dataframe(df, use_container_width=True)

# Risk insights
st.subheader("📈 Risk Intelligence Summary")

high_risk = df[df["Risk Level"].isin(["High", "Critical"])]

st.write(f"Detected **{len(high_risk)} high-risk assets** requiring immediate attention.")

if len(high_risk) > 0:
    st.warning("⚠️ Elevated risk detected across infrastructure segments.")

# Auto-hardening recommendations
if auto_hardening:
    st.subheader("🔧 Automated Hardening Recommendations")

    recommendations = []

    for _, row in high_risk.iterrows():
        if row["Patch Status (%)"] < 70:
            recommendations.append(f"{row['Asset']}: Apply critical patches immediately.")
        if row["Vulnerabilities"] > 10:
            recommendations.append(f"{row['Asset']}: Reduce exposed services and close unused ports.")
        if row["Exposure Score"] > 70:
            recommendations.append(f"{row['Asset']}: Segment network access and enforce least privilege.")

    if recommendations:
        for r in recommendations[:10]:
            st.write("•", r)
    else:
        st.success("No urgent hardening actions required.")

# Compliance snapshot
st.subheader("📑 Compliance Snapshot")

compliance_score = 100 - df["Risk Score"].mean()
st.progress(int(max(0, min(100, compliance_score))))
st.write(f"Estimated Compliance Score: **{compliance_score:.2f}%**")

# Footer
st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")