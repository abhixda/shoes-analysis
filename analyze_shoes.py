import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from scipy import stats

# ============================================
# 1. PANDAS - Load and explore data
# ============================================
print("=" * 50)
print("1. PANDAS - Data Loading & Exploration")
print("=" * 50)

# Load CSV file
df = pd.read_csv('shoes_sales_dataset.csv')

# Display first rows
print("\nFirst 5 rows:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# ============================================
# 2. NUMPY - Numerical calculations
# ============================================
print("\n" + "=" * 50)
print("2. NUMPY - Numerical Calculations")
print("=" * 50)

# Get numeric columns
numeric_cols = df.select_dtypes(include=[np.number]).columns

if len(numeric_cols) > 0:
    first_col = numeric_cols[0]
    print(f"\nUsing column: {first_col}")
    print(f"Mean: {np.mean(df[first_col]):.2f}")
    print(f"Median: {np.median(df[first_col]):.2f}")
    print(f"Std Dev: {np.std(df[first_col]):.2f}")
    print(f"Min: {np.min(df[first_col]):.2f}")
    print(f"Max: {np.max(df[first_col]):.2f}")

# ============================================
# 3. MATPLOTLIB - Basic Plotting
# ============================================
print("\n" + "=" * 50)
print("3. MATPLOTLIB - Creating Plots")
print("=" * 50)

if len(numeric_cols) > 0:
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Plot 1: Histogram
    axes[0, 0].hist(df[numeric_cols[0]], bins=20, color='skyblue', edgecolor='black')
    axes[0, 0].set_title(f'Histogram of {numeric_cols[0]}')
    axes[0, 0].set_xlabel(numeric_cols[0])
    axes[0, 0].set_ylabel('Frequency')
    
    # Plot 2: Box plot
    axes[0, 1].boxplot(df[numeric_cols[0]])
    axes[0, 1].set_title(f'Box Plot of {numeric_cols[0]}')
    axes[0, 1].set_ylabel(numeric_cols[0])
    
    # Plot 3: Line plot
    axes[1, 0].plot(df[numeric_cols[0]].head(50), marker='o')
    axes[1, 0].set_title(f'Line Plot - First 50 values')
    axes[1, 0].set_xlabel('Index')
    axes[1, 0].set_ylabel(numeric_cols[0])
    
    # Plot 4: Scatter plot
    if len(numeric_cols) > 1:
        axes[1, 1].scatter(df[numeric_cols[0]], df[numeric_cols[1]], alpha=0.5)
        axes[1, 1].set_title(f'Scatter: {numeric_cols[0]} vs {numeric_cols[1]}')
        axes[1, 1].set_xlabel(numeric_cols[0])
        axes[1, 1].set_ylabel(numeric_cols[1])
    
    plt.tight_layout()
    plt.savefig('shoes_analysis_plots.png', dpi=100)
    print("\n✓ Plots saved as 'shoes_analysis_plots.png'")
    plt.show()

# ============================================
# 4. SEABORN - Statistical visualizations
# ============================================
print("\n" + "=" * 50)
print("4. SEABORN - Statistical Visualizations")
print("=" * 50)

if len(numeric_cols) > 0:
    # Correlation heatmap
    if len(numeric_cols) > 1:
        plt.figure(figsize=(10, 8))
        correlation = df[numeric_cols].corr()
        sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0)
        plt.title('Correlation Heatmap')
        plt.tight_layout()
        plt.savefig('correlation_heatmap.png', dpi=100)
        print("✓ Correlation heatmap saved as 'correlation_heatmap.png'")
        plt.show()
        
        print("\nCorrelation Matrix:")
        print(correlation)

# ============================================
# 5. SCIKIT-LEARN - Data preprocessing
# ============================================
print("\n" + "=" * 50)
print("5. SCIKIT-LEARN - Data Preprocessing")
print("=" * 50)

if len(numeric_cols) > 0:
    # Standardize data
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(df[numeric_cols])
    
    print(f"\nOriginal data - Mean: {df[numeric_cols].mean().mean():.2f}, Std: {df[numeric_cols].std().mean():.2f}")
    print(f"Scaled data - Mean: {scaled_data.mean():.2f}, Std: {scaled_data.std():.2f}")

# ============================================
# 6. SCIPY - Statistical tests
# ============================================
print("\n" + "=" * 50)
print("6. SCIPY - Statistical Analysis")
print("=" * 50)

if len(numeric_cols) > 0:
    # Normality test
    statistic, p_value = stats.normaltest(df[numeric_cols[0]])
    print(f"\nNormality Test for {numeric_cols[0]}:")
    print(f"p-value: {p_value:.4f}")
    if p_value > 0.05:
        print("✓ Data appears to be normally distributed")
    else:
        print("✗ Data is NOT normally distributed")

print("\n" + "=" * 50)
print("Analysis Complete!")
print("=" * 50)

