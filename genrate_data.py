import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    'customerID': [f'CUST{str(i).zfill(5)}' for i in range(1, n+1)],
    'gender': np.random.choice(['Male', 'Female'], n),
    'SeniorCitizen': np.random.choice([0, 1], n, p=[0.85, 0.15]),
    'Partner': np.random.choice(['Yes', 'No'], n),
    'Dependents': np.random.choice(['Yes', 'No'], n),
    'tenure': np.random.randint(1, 73, n),
    'PhoneService': np.random.choice(['Yes', 'No'], n),
    'MultipleLines': np.random.choice(['Yes', 'No', 'No phone service'], n),
    'InternetService': np.random.choice(['Fiber optic', 'DSL', 'No'], n),
    'OnlineSecurity': np.random.choice(['Yes', 'No', 'No internet service'], n),
    'OnlineBackup': np.random.choice(['Yes', 'No', 'No internet service'], n),
    'DeviceProtection': np.random.choice(['Yes', 'No', 'No internet service'], n),
    'TechSupport': np.random.choice(['Yes', 'No', 'No internet service'], n),
    'StreamingTV': np.random.choice(['Yes', 'No', 'No internet service'], n),
    'StreamingMovies': np.random.choice(['Yes', 'No', 'No internet service'], n),
    'Contract': np.random.choice(['Month-to-month', 'One year', 'Two year'], n, p=[0.55, 0.24, 0.21]),
    'PaperlessBilling': np.random.choice(['Yes', 'No'], n),
    'PaymentMethod': np.random.choice(['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'], n),
    'MonthlyCharges': np.round(np.random.uniform(18, 118, n), 2),
    'TotalCharges': np.zeros(n)
}

df = pd.DataFrame(data)

# Calculate TotalCharges
df['TotalCharges'] = round(df['tenure'] * df['MonthlyCharges'], 2)

# Generate Churn (more realistic)
df['Churn'] = np.where(
    (df['Contract'] == 'Month-to-month') & (df['tenure'] < 12) & (df['MonthlyCharges'] > 70),
    'Yes',
    np.random.choice(['Yes', 'No'], n, p=[0.26, 0.74])
)

df.to_csv('data/telecom_churn.csv', index=False)
print("✅ 500 rows generated successfully!")