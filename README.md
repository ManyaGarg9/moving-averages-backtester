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

Results for the rule after paying a cost on each switch (buy-and-hold: about $4.37, max drawdown -33.7%, Sharpe 0.79 in the table above):

| Cost per switch | Final $1 | Max drawdown | Sharpe ratio |
|---|---|---|---|
| none | about $2.50 | -28.9% | 0.74 |
| 0.01% | about $2.48 | -29.0% | 0.74 |
| 0.05% | about $2.43 | -29.2% | 0.72 |
| 0.1% | about $2.36 | -29.6% | 0.70 |

Costs are an assumption. For a heavily traded fund like SPY, real costs are likely at the low end of this range.

### What I noticed

- In this test, the rule earned much less than buy-and-hold, at every cost level and every window length I tried.
- Its worst fall was somewhat smaller (-28.9% vs -33.7%), but it came at a different time. Buy-and-hold's worst point was 2020-03-23 (the COVID crash). The rule's worst point was 2023-04-26. So the rule was not safer in crashes, it just had a different bad stretch.
- Its Sharpe ratio was slightly lower than buy-and-hold's (0.74 vs about 0.78), so it was not better per unit of risk either.
- The rule trades rarely (54 switches), so costs barely matter. The gap most likely comes from the roughly 29% of days it spent in cash while SPY mostly rose.

### Parameter sensitivity

Same rule with different window lengths, with a 0.05% cost per switch. This run used data through the latest available day, so buy-and-hold shows $4.30 and Sharpe 0.78 here, slightly different from the table above.

| | Final $1 | Max drawdown | Sharpe | Switches |
|---|---|---|---|---|
| Buy and hold | 4.30 | -33.7% | 0.78 | 1 |
| 5/20 | 2.62 | -19.1% | 0.83 | 167 |
| 10/30 | 2.23 | -18.1% | 0.68 | 90 |
| 20/50 | 2.43 | -29.2% | 0.72 | 54 |
| 30/100 | 1.99 | -26.7% | 0.51 | 26 |
| 50/200 | 2.56 | -33.7% | 0.62 | 11 |

No window length came close to buy-and-hold's final value. Only 5/20 had a higher Sharpe ratio, and the gap is small. Results don't change smoothly with window length, which suggests they're mostly noise. Choosing the best-looking pair from this table would be overfitting, so the next step is an out-of-sample test.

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
- [x] Recalculate max drawdown and Sharpe ratio after costs
- [x] Parameter sensitivity: test other window lengths (10/30, 50/200, etc.) to see if the result holds up or only works for one setting
- [ ] Out-of-sample testing: choose settings on 2015 to 2021, then test on 2022 to 2026
- [ ] Add a regression against the market to estimate alpha and beta
- [ ] Monte Carlo resampling to check how much of the result could be luck
- [ ] Test on more than one fund, not just SPY
- [ ] Walk-forward testing (stretch goal)
- [ ] Event-driven version of the backtester (stretch goal)

## Limitations

- Tested on one fund over one time period, which was a strong stretch for US stocks.
- Costs are assumed, not measured.
- Past performance doesn't predict future results.

## Tools

Python, pandas, matplotlib, yfinance
