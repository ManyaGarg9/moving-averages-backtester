# Moving Average Backtester

**Status: in progress**

A backtest of a 20/50-day moving average crossover strategy on SPY (a fund that tracks the S&P 500), compared against simply buying and holding.

## Question

Would following a simple moving average rule have beaten buy-and-hold on SPY?

## How the strategy works

- Calculate the average closing **price** over the last 20 days and over the last 50 days.
- When the 20-day average is above the 50-day average, hold SPY. Otherwise, sit in cash.
- The signal is delayed by one day, because a day's averages are only known after the market closes. This avoids look-ahead bias (accidentally using information the strategy wouldn't have had).

## Data

Daily SPY prices from January 2015 to December 2, 2026, downloaded with the `yfinance` library. The strategy uses the Close price. Because the download runs up to the latest available day, the numbers below will shift slightly if the code is rerun later.

## Results

![Growth of $1](growth.png)

| | Final value of $1 | Max drawdown | Sharpe ratio |
|---|---|---|---|
| Buy and hold | about $4.37 | -33.7% | 0.79 |
| 20/50-day moving average rule (no costs) | about $2.50 | -28.9% | 0.74 |

Max drawdown is the biggest peak-to-bottom fall along the way. The Sharpe ratio is return per unit of bumpiness, annualized over 252 trading days, with the risk-free rate set to 0.

**How often the rule trades:** 54 switches between holding and cash over about 12 years (1.8% of trading days). It was holding SPY on about 71% of days.

### Trading costs

Final value of $1 for the rule, after paying a cost on each switch (buy-and-hold: about $4.37):

| Cost per switch | Rule's final $1 |
|---|---|
| none | about $2.50 |
| 0.01% | about $2.48 |
| 0.05% | about $2.43 |
| 0.1% | about $2.36 |

Costs are an assumption. For a heavily traded fund like SPY, real costs are likely at the low end of this range. Max drawdown and Sharpe ratio are not yet recalculated after costs.

### What I noticed

- In this test, the rule earned much less than buy-and-hold. At every cost level I tried, it still ended well below.
- Its worst fall was somewhat smaller (-28.9% vs -33.7%), but its Sharpe ratio was slightly lower (0.74 vs 0.79), so it was not better per unit of risk either.
- The rule trades rarely, so costs barely matter. The gap most likely comes from the roughly 29% of days it spent in cash while SPY mostly rose.

## Correction log

My first version built the moving averages from daily returns instead of prices, which produced a very different rule (339 switches) and misleading results. I found and fixed this, and the numbers above are from the corrected code.

## How to run it

```
pip install -r requirements.txt
python backtest.py
```

## Next steps

- [x] Max drawdown
- [x] Sharpe ratio
- [x] Trading costs at three levels
- [ ] Recalculate max drawdown and Sharpe ratio after costs
- [ ] Parameter sensitivity: test other window lengths (10/30, 50/200, etc.) to see if the result holds up or only works for one setting
- [
