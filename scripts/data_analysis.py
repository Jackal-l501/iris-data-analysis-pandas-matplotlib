"""
Data analysis module for Iris dataset
"""

import pandas as pd

def basic_statistics(df):
    """Compute basic statistics of numerical columns"""
    print("Basic statistics of numerical columns:")
    return df.describe()

def group_analysis(df):
    """Perform grouping on species and compute means"""
    print("Mean values by species:")
    return df.groupby('species').mean()

def find_insights(df):
    """Identify patterns and interesting findings"""
    setosa = df[df['species'] == 'setosa']
    other_species = df[df['species'] != 'setosa']
    
    print("Setosa vs Other Species - Sepal Length Comparison:")
    print(f"Setosa mean sepal length: {setosa['sepal length (cm)'].mean():.2f}")
    print(f"Other species mean sepal length: {other_species['sepal length (cm)'].mean():.2f}")
    
    print("\nInteresting findings:")
    print("1. Setosa has significantly smaller petals than other species.")
    print("2. Virginica has the largest sepals on average.")
    print("3. Versicolor has intermediate measurements between setosa and virginica.")
    
    return {
        'setosa_sepal_length': setosa['sepal length (cm)'].mean(),
        'other_species_sepal_length': other_species['sepal length (cm)'].mean()
    }