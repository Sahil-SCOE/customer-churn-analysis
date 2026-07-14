import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Customer Churn Analysis", layout="wide")
st.title("📊 Customer Churn Analysis & Business Insights")

# Load Data First
@st.cache_data
def load_data():
    # Use absolute path (change if your folder name is different)
    return pd.read_csv(r'C:\Users\sahil shaikh\Desktop\Customer Churn analysis\data\telecom_churn.csv')

df = load_data()

# Sidebar Filters
st.sidebar.header("Filters")
contract_filter = st.sidebar.multiselect(
    "Contract Type", 
    options=df['Contract'].unique(), 
    default=df['Contract'].unique()
)

tenure_range = st.sidebar.slider("Tenure (months)", 0, 72, (0, 72))

# Filter Data
filtered_df = df[
    (df['Contract'].isin(contract_filter)) &
    (df['tenure'].between(tenure_range[0], tenure_range[1]))
]

# Key Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Customers", len(filtered_df))
col2.metric("Churn Rate", f"{filtered_df['Churn'].value_counts(normalize=True).get('Yes', 0)*100:.1f}%")
col3.metric("Avg Monthly Charge", f"${filtered_df['MonthlyCharges'].mean():.2f}")
col4.metric("Avg Tenure", f"{filtered_df['tenure'].mean():.1f} months")

# Visualizations
tab1, tab2 = st.tabs(["Overview", "Recommendations"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        fig = px.histogram(filtered_df, x="tenure", color="Churn", title="Tenure by Churn")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.box(filtered_df, x="Contract", y="MonthlyCharges", color="Churn", title="Charges by Contract")
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("🔑 Key Recommendations")
    st.write("1. Offer discounts to convert Month-to-month to annual contracts")
    st.write("2. Focus on high monthly charge customers for retention offers")
    st.write("3. Improve service for Fiber optic users")

st.caption("Data Analyst Portfolio Project")