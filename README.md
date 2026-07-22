# Global Population Distribution Analysis

## 📊 Overview
This project focuses on analyzing and visualizing global population data using Python. The dataset is sourced from the World Bank and represents total population across countries.

## 📁 Dataset
Source: World Bank Open Data  
Indicator: Total Population (SP.POP.TOTL)

## 🎯 Objective
To visualize the distribution of population across countries and identify the most populated nations using data visualization techniques.

## 📈 Visualizations
- Bar Chart: Top 10 most populated countries (2024)
- Histogram: Distribution of population across all countries

## 🛠️ Technologies Used
- Python
- Pandas
- Matplotlib

## ⚙️ Workflow
1. Loaded the dataset from CSV file
2. Cleaned and preprocessed the data
3. Removed non-country aggregate entries
4. Selected the latest available year (2024)
5. Generated a bar chart for top 10 countries
6. Generated a histogram for population distribution

## 📊 Key Insights
- A small number of countries have very large populations
- Most countries fall into lower population ranges
- Population distribution is highly skewed

## 🚀 How to Run
```bash
pip install -r requirements.txt
python3 task1.py