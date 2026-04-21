# Primetrade.ai Data Science Intern Assignment
**Trader Performance vs Market Sentiment Analysis**

## Overview
This repository contains the solution for analyzing how market sentiment (Fear/Greed index) relates to trader behavior and performance on Hyperliquid.

## Project Structure
- `Trader_Analysis.ipynb`: Main Jupyter Notebook with data loading, merging, metric creation, plotting, and segment analysis.
- `fear_greed_index.csv` & `historical_data.csv`: (Ignored/Not pushed) The datasets.
- `*.png`: Visualizations of the insights generated from the notebook.
- `writeup.md`: Executive summary of methodology, insights, and proposed trading strategies.

## Setup Requirements
1. Python 3.10+
2. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```
3. Ensure `fear_greed_index.csv` and `historical_data.csv` are placed in the root directory.

## How to Run
- Launch jupyter notebook:
  ```bash
  jupyter notebook
  ```
- Open `Trader_Analysis.ipynb` and run all cells. Alternatively, simply view the `.ipynb` file on GitHub to see the pre-rendered outputs and charts.
