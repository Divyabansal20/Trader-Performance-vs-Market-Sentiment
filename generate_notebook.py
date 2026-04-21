import nbformat as nbf

nb = nbf.v4.new_notebook()

markdown_cells = []
code_cells = []

nb.cells.append(nbf.v4.new_markdown_cell("""
# Trader Performance vs Market Sentiment Analysis
Data Science / Analytics Intern Assignment
"""))

nb.cells.append(nbf.v4.new_markdown_cell("## Part A - Data Preparation"))
nb.cells.append(nbf.v4.new_code_cell("""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# 1. Load Datasets
print("Loading datasets...")
fg_df = pd.read_csv('fear_greed_index.csv')
hd_df = pd.read_csv('historical_data.csv')

# Document Missing/Duplicates
print("Fear/Greed Data - Missing Values:")
print(fg_df.isnull().sum())
print(f"Fear/Greed Data - Duplicates: {fg_df.duplicated().sum()}")
print(f"Fear/Greed Data - Shape: {fg_df.shape}\\n")

print("Historical Data - Missing Values:")
print(hd_df.isnull().sum())
print(f"Historical Data - Duplicates: {hd_df.duplicated().sum()}")
print(f"Historical Data - Shape: {hd_df.shape}\\n")
"""))

nb.cells.append(nbf.v4.new_code_cell("""
# 2. Convert timestamps and align
# Fear/Greed data is at daily level
fg_df['Date'] = pd.to_datetime(fg_df['date'])

# Historical data 'Timestamp IST' to Date
hd_df['Date'] = pd.to_datetime(hd_df['Timestamp IST'], format='mixed', dayfirst=True).dt.normalize()

# Merge datasets
hd_df = hd_df.merge(fg_df[['Date', 'value', 'classification']], on='Date', how='inner')
print("Merged Data Shape:", hd_df.shape)
"""))

nb.cells.append(nbf.v4.new_code_cell("""
# 3. Create Key Metrics
# Determine Trade Side for Long/Short analysis
long_directions = ['Buy', 'Open Long', 'Close Short', 'Long > Short']
hd_df['Position_Side'] = hd_df['Direction'].apply(lambda x: 'Long' if x in long_directions else 'Short')

# Create a DataFrame for daily trader metrics
daily_metrics = hd_df.groupby(['Date', 'Account', 'classification']).agg(
    Daily_PnL=('Closed PnL', 'sum'),
    Average_Trade_Size=('Size USD', 'mean'),
    Trade_Count=('Trade ID', 'count'),
    Long_Count=('Position_Side', lambda x: (x == 'Long').sum()),
    Short_Count=('Position_Side', lambda x: (x == 'Short').sum()),
    Pos_PnL_Trades=('Closed PnL', lambda x: (x > 0).sum()),
    Total_PnL_Trades=('Closed PnL', lambda x: (x != 0).sum())
).reset_index()

daily_metrics['Win_Rate'] = np.where(
    daily_metrics['Total_PnL_Trades'] > 0, 
    daily_metrics['Pos_PnL_Trades'] / daily_metrics['Total_PnL_Trades'], 
    np.nan
)
daily_metrics['Long_Short_Ratio'] = daily_metrics['Long_Count'] / (daily_metrics['Short_Count'] + 1e-9)

print("Sample Daily Metrics:")
daily_metrics.head()
"""))

nb.cells.append(nbf.v4.new_markdown_cell("## Part B - Analysis"))
nb.cells.append(nbf.v4.new_code_cell("""
# Group sentiment classes to just 'Fear' and 'Greed'
def group_sentiment(c):
    if 'Fear' in c: return 'Fear'
    if 'Greed' in c: return 'Greed'
    return 'Neutral'

daily_metrics['Sentiment_Group'] = daily_metrics['classification'].apply(group_sentiment)
daily_metrics = daily_metrics[daily_metrics['Sentiment_Group'] != 'Neutral']

# 1. Does performance differ between Fear vs Greed days?
perf_comparison = daily_metrics.groupby('Sentiment_Group')[['Daily_PnL', 'Win_Rate']].mean().reset_index()

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
sns.barplot(data=perf_comparison, x='Sentiment_Group', y='Daily_PnL')
plt.title('Average Daily PnL by Sentiment')

plt.subplot(1, 2, 2)
sns.barplot(data=perf_comparison, x='Sentiment_Group', y='Win_Rate')
plt.title('Average Win Rate by Sentiment')
plt.tight_layout()
plt.savefig('performance_sentiment.png')
plt.show()

print("Performance differance:")
print(perf_comparison)
"""))

nb.cells.append(nbf.v4.new_code_cell("""
# 2. Do traders change behavior based on sentiment?
behavior_comparison = daily_metrics.groupby('Sentiment_Group')[['Trade_Count', 'Average_Trade_Size', 'Long_Short_Ratio']].median().reset_index()

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
sns.barplot(data=behavior_comparison, x='Sentiment_Group', y='Trade_Count', ax=axes[0])
axes[0].set_title('Median Daily Trade Frequency')

sns.barplot(data=behavior_comparison, x='Sentiment_Group', y='Average_Trade_Size', ax=axes[1])
axes[1].set_title('Median Trade Size (USD)')

sns.barplot(data=behavior_comparison, x='Sentiment_Group', y='Long_Short_Ratio', ax=axes[2])
axes[2].set_title('Median Long/Short Ratio')

plt.tight_layout()
plt.savefig('behavior_sentiment.png')
plt.show()

print("Behavior difference:")
print(behavior_comparison)
"""))

nb.cells.append(nbf.v4.new_code_cell("""
# 3. Identify Segments
# Aggregate per trader to find segments
trader_profiles = daily_metrics.groupby('Account').agg(
    Total_Trades=('Trade_Count', 'sum'),
    Total_PnL=('Daily_PnL', 'sum'),
    Avg_Size=('Average_Trade_Size', 'mean')
).reset_index()

# Segment 1: Frequent vs Infrequent Traders (split by median)
freq_median = trader_profiles['Total_Trades'].median()
trader_profiles['Frequency_Segment'] = np.where(trader_profiles['Total_Trades'] >= freq_median, 'Frequent', 'Infrequent')

# Segment 2: Large Size vs Small Size (Proxy for Account/Leverage size)
size_median = trader_profiles['Avg_Size'].median()
trader_profiles['Size_Segment'] = np.where(trader_profiles['Avg_Size'] >= size_median, 'Large_Size', 'Small_Size')

# Merge segments back to daily metrics
daily_metrics = daily_metrics.merge(trader_profiles[['Account', 'Frequency_Segment', 'Size_Segment']], on='Account', how='left')

# Analyze Behavior by Segment across Sentiments
plt.figure(figsize=(10, 5))
sns.barplot(data=daily_metrics, x='Sentiment_Group', y='Daily_PnL', hue='Size_Segment')
plt.title('Daily PnL by Size Segment across Sentiment')
plt.savefig('segment_size_pnl.png')
plt.show()

plt.figure(figsize=(10, 5))
sns.barplot(data=daily_metrics, x='Sentiment_Group', y='Daily_PnL', hue='Frequency_Segment')
plt.title('Daily PnL by Frequency Segment across Sentiment')
plt.savefig('segment_freq_pnl.png')
plt.show()
"""))

nb.cells.append(nbf.v4.new_markdown_cell("""
## Part C - Actionable Output

Based on the insights:
1. **Rule of Thumb for Large Size Segment**: Adjust position sizing based on sentiment...
2. **Strategy for Frequent Traders**: ...
(Detailed in the write-up)
"""))

with open('Trader_Analysis.ipynb', 'w') as f:
    nbf.write(nb, f)
print("Notebook generated: Trader_Analysis.ipynb")
