"""
Main script to run the Iris dataset analysis
"""

import warnings
warnings.filterwarnings('ignore')

# Import our custom modules
from data_loading import load_data_from_csv, explore_data, clean_data
from data_analysis import basic_statistics, group_analysis, find_insights
from visualization import setup_plot_style, create_main_visualizations, create_additional_visualizations

def main():
    """Main function to run the analysis"""
    print("Iris Data Analysis with Pandas and Matplotlib")
    print("=" * 50)
    
    # Task 1: Load and explore data
    print("\n=== TASK 1: LOAD AND EXPLORE DATASET ===")
    df = load_data_from_csv()
    df = explore_data(df)
    df = clean_data(df)
    
    # Task 2: Analyze data
    print("\n=== TASK 2: DATA ANALYSIS ===")
    stats = basic_statistics(df)
    print(stats)
    
    species_means = group_analysis(df)
    print(species_means)
    
    insights = find_insights(df)
    
    # Task 3: Visualize data
    print("\n=== TASK 3: DATA VISUALIZATION ===")
    setup_plot_style()
    create_main_visualizations(df, species_means)
    create_additional_visualizations(df)
    
    # Summary
    print("\n=== SUMMARY ===")
    print("Key Findings from the Iris Dataset Analysis:")
    print("1. The dataset contains 150 samples with 4 features and 1 target variable (species).")
    print("2. There are no missing values in the dataset.")
    print("3. Setosa has the smallest petals and smallest sepals on average.")
    print("4. Virginica has the largest petals and largest sepals on average.")
    print("5. Versicolor has measurements that fall between setosa and virginica.")
    print("6. Sepal width has the most normal distribution among all features.")
    print("7. There is a strong positive correlation between petal length and sepal length.")
    print("8. The features show clear separation between species.")

if __name__ == "__main__":
    main()