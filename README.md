# Customer Churn Analysis & Business Insights Dashboard

**Data Analyst Portfolio Project**

**Goal**: Analyze telecom customer data to identify churn patterns and provide actionable business recommendations.

## 📊 Key Insights
- Overall Churn Rate: ~26.5%
- Month-to-month customers churn **3x more** than long-term contracts
- Customers with Monthly Charges > $70 have significantly higher churn
- Electronic Check payment method shows highest churn rate

## 🛠️ Tech Stack
- Python (Pandas, Plotly, Seaborn)
- Streamlit (Interactive Dashboard)
- Exploratory Data Analysis (EDA)

## 📁 Project Structure
- `data/` → Raw dataset (500+ rows)
- `notebooks/` → EDA Jupyter notebooks
- `src/` → Reusable analysis scripts
- `dashboard/` → Interactive Streamlit app

## 🚀 How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run Dashboard
streamlit run dashboard/app.py