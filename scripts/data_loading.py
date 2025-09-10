"""
Data loading and exploration module for Iris dataset analysis
"""

import pandas as pd
import numpy as np
from sklearn.datasets import load_iris

def load_iris_data():
    """Load Iris dataset from sklearn and save to CSV"""
    iris = load_iris()
    iris_df = pd.DataFrame(iris.data, columns=iris.feature_names)
    iris_df['species'] = iris.target
    iris_df['species'] = iris_df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
    
    # Save to CSV
    iris_df.to_csv('../data/iris_dataset.csv', index=False)
    
    return iris_df

def load_data_from_csv():
    """Load data from CSV file with error handling"""
    try:
        df = pd.read_csv('../data/iris_dataset.csv')
        print("Dataset loaded successfully!")
        return df
    except FileNotFoundError:
        print("Error: CSV file not found. Loading from sklearn...")
        return load_iris_data()
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return None

def explore_data(df):
    """Explore the dataset structure"""
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nDataset info:")
    print(df.info())
    
    print("\nDataset shape:", df.shape)
    
    print("\nData types:")
    print(df.dtypes)
    
    print("\nMissing values:")
    print(df.isnull().sum())
    
    return df

def clean_data(df):
    """Clean the dataset by handling missing values"""
    if df.isnull().sum().sum() > 0:
        print("Handling missing values...")
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        for col in numerical_cols:
            df[col].fillna(df[col].median(), inplace=True)
        
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            df[col].fillna(df[col].mode()[0], inplace=True)
    else:
        print("No missing values found.")
    
    return df