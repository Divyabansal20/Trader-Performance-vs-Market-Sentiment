# Trader Performance vs Market Sentiment analysis

## Methodology
To uncover the patterns detailing how market sentiment relates to trader behavior, the analysis was conducted systematically:
1. **Data Cleaning & Alignment**: Converted `date` and `Timestamp IST` fields to standardized DateTime objects, accounting for day-first formatting. Generated robust daily trader metrics (e.g., Daily PnL, Win Rate, Median Trade Size, Daily Frequency). 
2. **Sentiment Grouping**: Condensed sentiment into robust categories (`Fear` vs `Greed`), filtering out purely neutral days for stark contrast comparisons.
3. **Behavioral Segmentation**: Separated accounts into discrete behavioral cohorts based on their all-time medians: **Frequency**(Frequent vs. Infrequent) and **Position Size**(Large Size vs. Small Size).

## Insights & Evidence
**1. Contrarian Position Sizing Pays off in Fear**
Unexpectedly, traders scaling into large positions perform exceptionally well during `Fear` days. Highly-capitalized traders generated an average daily PnL of ~$9,540 during Fear vs merely ~$3,347 during Greed. Conversely, smaller players execute stronger PnL in uptrend `Greed` environments ($4,589 vs $2,575), indicating smaller traders do better trend-following, while whales do better catching dips.

**2. Divergent Long/Short Biases**
Traders notably alter their directional exposure based on sentiment. During `Fear` days, the average trader runs a balanced/long bias (Long/Short ratio = ~1.03). Strangely, during `Greed` days, traders aggressively shift towards shorting the market (Long/Short ratio = ~0.87), trying to call the top rather than participate in the exuberance.

**3. Volatility Enables High-Frequency Performance**
`Fear` days predictably induce a higher median trade frequency per account (31 vs 28 trades) while decreasing average trade sizes globally ($1,853 vs $2,004). Frequent day traders directly benefit from this panic-infused volatility, securing ~$5,720 daily PnL in Fear compared to ~$3,912 in Greed regimes.

## Actionable Strategy Recommendations
Based on empirical findings, here are two robust rules of thumb for strategy formulation:

* **Rule 1: Scale Size Inversely to Sentiment (For Large Accounts)**
  * *Strategy*: If operating a larger leveraged account (Segment X), actively increase buying power/position sizes during "Fear" periods as dip-buying edges are mathematically amplified. Cap leverage heavily during "Greed" periods. 
* **Rule 2: Modulate Trade Frequency by Regime**
  * *Strategy*: High-frequency/scalping algorithms should increase trade execution throughput exclusively during "Fear" days to capitalize on elevated volatility. During "Greed" days, switch to a lower-frequency, trend-following approach as "Infrequent" traders statistically outperform (PnL ~$4,854 vs ~$3,912) in smooth upward regimes.
