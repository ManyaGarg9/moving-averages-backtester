# Moving Average Backtester

**Status: in progress**

A backtest of a 20/50-day moving average crossover strategy on SPY (a fund that tracks the S&P 500), compared against simply buying and holding.

## Question

Would following a simple moving average rule have beaten buy-and-hold on SPY?

## How the strategy works

- Calculate the average closing price over the last 20 days and over the last 50 days.
- When the 20-day average is above the 50-day average, hold SPY. Otherwise, sit in cash.
- The signal is delayed by one day, because a day's averages are only known after the market closes. This avoids look-ahead bias (accidentally using information the strategy wouldn't have had).

## Data

Daily SPY prices from January 2015 to November 2026, downloaded with the `yfinance` library. The strategy uses the Close price.

## Results so far

![Growth of $1](growth.png)

| | Final value of $1 | Max drawdown | Sharpe ratio |
|---|---|---|---|
| Buy and hold | about $4.33 | -33.7% | 0.79 |
| 20/50-day moving average rule | about $2.40 | -17.2% | 0.83 |

These results are **before trading costs**. Sharpe ratios are annualized (252 trading days) with the risk-free rate set to 0.

**What I noticed:** The rule earned much less than buy-and-hold, but its worst peak-to-bottom fall was about half as large, and its Sharpe ratio was slightly higher. The Sharpe gap is small, so I wouldn't call the rule better. The rule switches in and out often, so trading costs could change this comparison. That's the next thing I'm adding.

## How to run it

```
pip install -r requirements.txt
python backtest.py
```

## Next steps

- [ ] Add trading costs and slippage
- [ ] Calculate max drawdown (the biggest peak-to-bottom fall)
- [ ] Calculate the Sharpe ratio (return relative to how bumpy the ride was)
- [ ] Parameter sensitivity: test other window lengths (10/30, 50/200, etc.) to see if the result holds up or only works for one setting
- [ ] Out-of-sample testing: choose settings on 2015 to 2021, then test on 2022 to 2026
- [ ] Add a regression against the market to estimate alpha and beta
- [ ] Test on more than one fund, not just SPY
- [ ] Walk-forward testing 
- [ ] Monte Carlo resampling to check how much of the result could be luck 
- [ ] Event-driven version of the backtester

## Limitations

- Tested on one fund over one time period, which was a strong stretch for US stocks.
- No trading costs yet.
- Past performance doesn't predict future results.

## Tools

Python, pandas, matplotlib, yfinance
