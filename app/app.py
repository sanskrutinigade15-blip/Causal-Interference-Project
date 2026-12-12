import streamlit as st

st.set_page_config(
    page_title="Causal Inference Project",
    page_icon="📊",
    layout="wide"
)

st.title("Causal Inference & Synthetic Control Engine")
st.subheader("Algorithmic Pricing Analysis")

st.write("""
Welcome to our integrated real estate analytics project.

Use the navigation menu on the left to explore the three dashboards:
""")

st.markdown("""
### 📊 Causal Impact Visualization
Explore causal impact, actual vs counterfactual trends and pricing effects.

### 🏠 Pricing Simulator
Estimate property prices and explore different pricing scenarios.

### 📈 Executive Report
Explore market insights, property trends and key business recommendations.
""")

st.info("Select a dashboard from the navigation menu on the left.")