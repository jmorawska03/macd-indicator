# MACD Financial Indicator Analysis
A Python-based project developed for the **Numerical Methods** course, focused on implementing and analyzing the Moving Average Convergence Divergence (MACD) indicator using historical WIG20 index data. The project generates buy and sell signals and simulates a trading strategy based on these signals.

## Project Overview
The MACD calculation is based on **Exponential Moving Averages (EMA)**, which give more weight to recent prices. The project uses 12- and 26-period EMAs to calculate MACD, and a 9-period EMA for the SIGNAL line:
`MACD = EMA12 − EMA26`

Crossing of the MACD and SIGNAL lines is used to identify potential trading indications, with an upward crossover indicating a buy and a downward crossover indicating a sell.

## Technologies
* **Language:** Python 3
* **Libraries:** `pandas` for data processing and `matplotlib.pyplot` for trading signals visualization.

## Key Features
* **Signal Generation:** Detects potential buy and sell signals based on MACD and SIGNAL line crossovers.
* **Trading Simulation:** Simulates transactions based on generated MACD signals.
* **Wallet Management:** Manages cash and held assets throughout the simulation, updating the portfolio after each transaction. The algorithm also accounts for transaction fees, waiting periods between trades and tracks profitable and loss-making transactions to determine the final wallet value.
* **Data Visualization:** Generates charts presenting WIG20 prices, MACD and SIGNAL lines, trading signals and wallet values.

## Report
The detailed description of the algorithms, results and diagrams are presented in the project report.
**[View the full report (sprawozdanie.pdf)](Sprawozdanie.pdf)**

## Setup and Execution
1. Install required libraries:
```bash
pip install pandas matplotlib
```
2. Use provided historical WIG20 dataset.
3. Run the script:

```bash
python macd.py
```
The generated plots will appear in the `Plots/` folder.

## Project Conclusions
The analysis showed that MACD can be useful for identifying market trends, but delayed and false signals can negatively affect trading results, especially during strong downward trends and periods of increased market volatility. The implemented strategy produced 3 profitable and 8 loss-making transactions, showing that relying solely on MACD can lead to a high number of unsuccessful trades. Therefore, MACD should not be used as a standalone investment decision tool. Its effectiveness could be improved by combining it with other indicators or additional filters to reduce false signals.

