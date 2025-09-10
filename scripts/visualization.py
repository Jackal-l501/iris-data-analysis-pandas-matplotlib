"""
Data visualization module for Iris dataset
"""

import matplotlib.pyplot as plt
import seaborn as sns

def setup_plot_style():
    """Set up consistent plot style"""
    plt.style.use('seaborn-v0_8')
    sns.set_palette("husl")

def create_main_visualizations(df, species_means):
    """Create the four required visualizations"""
    # Create a figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Iris Dataset Analysis', fontsize=16, fontweight='bold')
    
    # 1. Line chart (using index as pseudo-time)
    df['sepal length (cm)'].plot(ax=axes[0, 0], color='teal')
    axes[0, 0].set_title('Trend of Sepal Length Measurements')
    axes[0, 0].set_xlabel('Measurement Index')
    axes[0, 0].set_ylabel('Sepal Length (cm)')
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. Bar chart showing average petal length per species
    species_means['petal length (cm)'].plot(kind='bar', ax=axes[0, 1], color=['lightcoral', 'lightblue', 'lightgreen'])
    axes[0, 1].set_title('Average Petal Length by Species')
    axes[0, 1].set_xlabel('Species')
    axes[0, 1].set_ylabel('Petal Length (cm)')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # 3. Histogram of sepal width distribution
    df['sepal width (cm)'].plot(kind='hist', ax=axes[1, 0], bins=15, color='purple', alpha=0.7, edgecolor='black')
    axes[1, 0].set_title('Distribution of Sepal Width')
    axes[1, 0].set_xlabel('Sepal Width (cm)')
    axes[1, 0].set_ylabel('Frequency')
    
    # 4. Scatter plot of sepal length vs petal length
    colors = {'setosa': 'red', 'versicolor': 'green', 'virginica': 'blue'}
    for species, color in colors.items():
        species_data = df[df['species'] == species]
        axes[1, 1].scatter(species_data['sepal length (cm)'], 
                          species_data['petal length (cm)'], 
                          c=color, label=species, alpha=0.7)
    axes[1, 1].set_title('Sepal Length vs Petal Length')
    axes[1, 1].set_xlabel('Sepal Length (cm)')
    axes[1, 1].set_ylabel('Petal Length (cm)')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../outputs/iris_analysis_visualizations.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_additional_visualizations(df):
    """Create additional visualizations with Seaborn"""
    plt.figure(figsize=(12, 8))
    
    # Boxplot to show distribution of features by species
    plt.subplot(2, 2, 1)
    sns.boxplot(x='species', y='sepal length (cm)', data=df)
    plt.title('Sepal Length by Species')
    plt.xticks(rotation=45)
    
    plt.subplot(2, 2, 2)
    sns.boxplot(x='species', y='petal length (cm)', data=df)
    plt.title('Petal Length by Species')
    plt.xticks(rotation=45)
    
    plt.subplot(2, 2, 3)
    sns.violinplot(x='species', y='sepal width (cm)', data=df)
    plt.title('Sepal Width Distribution by Species')
    plt.xticks(rotation=45)
    
    plt.subplot(2, 2, 4)
    sns.scatterplot(x='sepal length (cm)', y='petal length (cm)', hue='species', data=df, palette='viridis')
    plt.title('Sepal vs Petal Length by Species')
    
    plt.tight_layout()
    plt.savefig('../outputs/additional_visualizations.png', dpi=300, bbox_inches='tight')
    plt.show()