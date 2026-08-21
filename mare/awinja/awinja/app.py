import streamlit as st
import numpy as np

st.title("🧬 AWINJA MVP")
st.markdown("**Clinical Trial Simulation – Sample Size Estimator**")

effect_size = st.slider("Expected Effect Size", 0.2, 1.5, 0.5)
power = st.slider("Power", 0.7, 0.95, 0.80)
dropout = st.slider("Dropout Rate (%)", 0, 40, 15) / 100
reduction = st.slider("Digital Twin Control Arm Reduction", 0.0, 0.5, 0.3)

# Simple sample size estimate
n = int(np.ceil((16 / (effect_size ** 2)) / (1 - dropout)))
n_awinja = int(n * (1 - reduction))

st.metric("Traditional Total Patients (approx)", n * 2)
st.metric("AWINJA-Assisted Total Patients (approx)", n + n_awinja)
st.success(f"Potential reduction: {n - n_awinja} patients in control arm")
