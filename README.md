# Shoes Sales Analysis Project 👟

A comprehensive data analysis project for shoes sales using Python, pandas, matplotlib, seaborn, and scikit-learn.

## 📊 Project Overview

This project analyzes shoes sales data with 1,000 sales records. It provides statistical analysis, data visualization, and machine learning preprocessing for shoe sales insights.

**Dataset:** `shoes_sales_dataset.csv` (1,000 records)

## 📋 Dataset Features

- **Sale_ID**: Unique identifier for each sale
- **Date**: Sale date
- **Brand**: Shoe brand (Nike, Adidas, Skechers, New Balance, etc.)
- **Shoe_Type**: Type of shoe
- **Color**: Shoe color
- **Country**: Country of sale
- **Sales_Channel**: Online or Retail
- **Price_USD**: Price in USD
- **Units_Sold**: Number of units sold
- **Revenue_USD**: Total revenue from sale

## 🛠 Technologies Used

- **Python 3.14**
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Matplotlib**: Data visualization
- **Seaborn**: Statistical visualization
- **Scikit-learn**: Machine learning preprocessing
- **SciPy**: Statistical analysis

## 📁 Project Structure

```
shoes-analysis/
├── README.md                          # Project documentation
├── analyze_shoes.py                   # Main analysis script
├── shoes_sales_dataset.csv            # Dataset
├── shoes_analysis_plots.png           # Generated plots
├── correlation_heatmap.png            # Correlation visualization
└── analysis/                          # Virtual environment
    ├── bin/
    ├── lib/
    └── include/
```

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/shoes-analysis.git
cd shoes-analysis
```

### 2. Create Virtual Environment
```bash
python3 -m venv analysis
source analysis/bin/activate  # On macOS/Linux
# or
analysis\Scripts\activate     # On Windows
```

### 3. Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy
```

## ▶️ Running the Analysis

Execute the main analysis script:

```bash
python analyze_shoes.py
```

This will:
- Load and explore the dataset
- Generate statistical summaries
- Create visualizations (histograms, box plots, scatter plots)
- Generate correlation heatmap
- Perform data preprocessing
- Run statistical normality tests

## 📊 Analysis Output

The script generates:

1. **Dataset Overview**: 1,000 sales records with 10 columns
2. **Statistical Summary**: 
   - Average Price: $137.86
   - Price Range: $31.02 - $249.94
   - Average Units Sold: 10.58

3. **Visualizations**:
   - `shoes_analysis_plots.png`: 4-panel plot with histograms, box plots, line plots
   - `correlation_heatmap.png`: Correlation matrix heatmap

4. **Key Findings**:
   - Strong correlation between Units_Sold and Revenue (0.73)
   - Price has moderate correlation with Revenue (0.59)
   - Price data is NOT normally distributed

## 📈 Key Insights

- **Revenue Driver**: Units sold is the strongest predictor of revenue
- **Price Distribution**: Non-normal distribution suggests varied pricing strategy
- **Standardization**: Data is standardized for ML models (mean=0, std=1)

## 🔧 Customization

Edit `analyze_shoes.py` to:
- Change data visualization parameters
- Add new statistical tests
- Implement machine learning models
- Filter data by specific brands/countries

## 📝 Example Usage

```python
import pandas as pd

# Load data
df = pd.read_csv('shoes_sales_dataset.csv')

# Filter by brand
nike_sales = df[df['Brand'] == 'Nike']

# Calculate average revenue
avg_revenue = df['Revenue_USD'].mean()
print(f"Average Revenue: ${avg_revenue:.2f}")

# Group by brand
brand_stats = df.groupby('Brand')['Revenue_USD'].sum()
print(brand_stats)
```

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👤 Author

**Abhinav Mishra**
- GitHub: [@abhinavmishra](https://github.com/abhinavmishra)

## 📧 Contact

For questions or suggestions, feel free to reach out!

## 🙏 Acknowledgments

- Shoe sales dataset
- Open source libraries: pandas, matplotlib, seaborn, scikit-learn

---

**Last Updated**: April 28, 2026
