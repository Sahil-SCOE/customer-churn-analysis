import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    return pd.read_csv('data/telecom_churn.csv')

def basic_info(df):
    print("Dataset Shape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nChurn Rate:", df['Churn'].value_counts(normalize=True) * 100)
    print("\nMissing Values:\n", df.isnull().sum())

def main():
    df = load_data()
    basic_info(df)
    
    # Visualizations
    plt.figure(figsize=(15, 10))
    
    plt.subplot(2,2,1)
    sns.countplot(data=df, x='Contract', hue='Churn')
    plt.title('Churn by Contract Type')
    
    plt.subplot(2,2,2)
    sns.boxplot(data=df, x='Churn', y='MonthlyCharges')
    plt.title('Monthly Charges vs Churn')
    
    plt.subplot(2,2,3)
    sns.histplot(data=df, x='tenure', hue='Churn', bins=30)
    plt.title('Tenure Distribution by Churn')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()