# Iris Data Analysis with Pandas and Matplotlib

This project demonstrates comprehensive data analysis and visualization techniques using Python's Pandas and Matplotlib libraries on the classic Iris dataset.

## Project Structure
iris-data-analysis/
│
├── data/ # Contains the dataset
├── notebooks/ # Jupyter notebooks for interactive analysis
├── scripts/ # Python modules for data processing
├── outputs/ # Generated visualizations and results
├── requirements.txt # Project dependencies
└── README.md # Project documentation

text

## Setup

1. Clone this repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the main analysis script:
python scripts/main.py

text

Or open the Jupyter notebook for interactive analysis:
jupyter notebook notebooks/iris_analysis.ipynb

text

## Results

The analysis generates several visualizations saved in the `outputs/` directory:

1. `iris_analysis_visualizations.png` - Four-panel visualization with line chart, bar chart, histogram, and scatter plot
2. `additional_visualizations.png` - Additional visualizations using Seaborn

## Key Findings

1. The dataset contains 150 samples with 4 features and 1 target variable (species)
2. Setosa has the smallest petals and smallest sepals on average
3. Virginica has the largest petals and largest sepals on average
4. Versicolor has measurements that fall between setosa and virginica
5. Strong positive correlation exists between petal length and sepal length