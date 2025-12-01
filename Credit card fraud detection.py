import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

# Hi! This is Nikunj's Fraud Detection Project.
# I am using Logistic Regression because it's good for binary (Yes/No) classification.

def get_data(filepath):
    """
    I created this function to load the data. 
    If the file isn't found, I generate fake data so the code doesn't crash 
    (useful for testing on different computers).
    """
    try:
        df = pd.read_csv(filepath)
        print("Success: Loaded real dataset!")
    except FileNotFoundError:
        print("Warning: CSV not found. Generating mock data for testing...")
        # Creating fake data that looks like the real Kaggle dataset
        # 'Class' 0 is Normal, 1 is Fraud
        data = {
            'Time': np.random.randint(0, 100000, 1000),
            'Amount': np.random.uniform(0, 500, 1000),
            'Class': np.random.choice([0, 1], 1000, p=[0.95, 0.05]) # 5% fraud rate
        }
        # Adding V1 to V28 (the anonymized features)
        for i in range(1, 29):
            data[f'V{i}'] = np.random.normal(0, 1, 1000)
        df = pd.DataFrame(data)
    
    return df

def analyze_fraud(df):
    # First, I want to see how many fraud cases there are vs normal ones.
    counts = df['Class'].value_counts()
    print("\n--- Transaction Counts ---")
    print(counts)
    
    # I'm using a heatmap to see which features correlate with Fraud.
    # If a square is red, it means those two things are related.
    plt.figure(figsize=(10, 8))
    # I'm only plotting a few columns to keep it readable
    cols = ['Class', 'Amount', 'Time', 'V1', 'V2', 'V3', 'V4', 'V5']
    sns.heatmap(df[cols].corr(), annot=True, cmap='coolwarm')
    plt.title("My Analysis: What relates to Fraud?")
    plt.show()

def build_model(df):
    # Separating the answers (y) from the data (X)
    X = df.drop('Class', axis=1)
    y = df['Class']

    # Splitting data: 80% for training, 20% for testing
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # I chose Logistic Regression because it's efficient.
    # Increasing max_iter so it doesn't get stuck.
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    # Let's see how well it guesses
    predictions = model.predict(X_test)
    
    print("\n--- How well did my model do? ---")
    print(classification_report(y_test, predictions))

# Main execution
if __name__ == "__main__":
    # 1. Load Data
    my_data = get_data('creditcard.csv')
    
    # 2. Look at the data
    print(my_data.head())
    
    # 3. Analyze Patterns
    analyze_fraud(my_data)
    
    # 4. Run the AI model
    build_model(my_data)