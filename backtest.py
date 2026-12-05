import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# GETTING THE DATA
data = yf.download("SPY", start="2015-01-01")
print(data.head())
print(data.tail())

print(data.columns)

close = data["Close"]["SPY"]
print(close)

# CALCULATE RETURNS
returns = close.pct_change()
print(returns)

# CALCULATE MOVING AVERAGES
moving_avg20 = close.rolling(20).mean()
moving_avg50 = close.rolling(50).mean()
print(moving_avg20)
print(moving_avg50)

# SIGNAL AND POSITION: position shifted by 1 as we act on the signal from previous day
signal = (moving_avg20 > moving_avg50).astype(int)
#print(signal.head(60))
print(signal.value_counts())

position = signal.shift(1)

#print(pd.concat([signal, position], axis=1, keys=["signal", "position"]).tail(50))

# STRATEGY RETURNS
returns = returns.fillna(0)
strategy_returns = returns * position
print(strategy_returns.head())

strategy_returns = strategy_returns.fillna(0)
growth_strategy = (1 + strategy_returns).cumprod()
growth_buyhold = (1 + returns).cumprod()

print(growth_buyhold.tail(1))
print(growth_strategy.tail(1))

# MAX DRAWDOWNS
peak_buyhold = growth_buyhold.cummax()
print(peak_buyhold.head())
print(peak_buyhold.tail())

peak_strategy = growth_strategy.cummax()
print(peak_strategy.head())
print(peak_strategy.tail())

drawdown_buyhold = (growth_buyhold/peak_buyhold) - 1
drawdown_strategy = (growth_strategy/peak_strategy) - 1

print(drawdown_buyhold.min())
print(drawdown_strategy.min())

# SHARPE RATIOS
mean1 = returns.mean()
std1 = returns.std()
sharpe1 = mean1/std1
sharpe_buyhold_annualised = sharpe1 * (252**0.5) #252 is number of trading days in a year

mean2 = strategy_returns.mean()
std2 = strategy_returns.std()
sharpe2 = mean2/std2
sharpe_strategy_annualised = sharpe2 * (252**0.5)

print(sharpe_buyhold_annualised)
print(sharpe_strategy_annualised)

print(drawdown_buyhold.idxmin())
print(drawdown_strategy.idxmin())

# HOW OFTEN THE RULE TRADES
trades = position.diff().abs()
trades = trades.fillna(0)
print(trades.sum())
switch_rate = trades.sum() / len(trades)
print(switch_rate)

# TESTING THE RULE WITH DIFFERENT TRADE COSTS
for c in [0.0001, 0.0005, 0.001]: 
    costs = trades * c
    strategy_returns_net = strategy_returns - costs
    growth = (1+strategy_returns_net).cumprod()
    peak = growth.cummax()
    drawdown = ((growth/peak) - 1).min()
    mean = strategy_returns_net.mean()
    std = strategy_returns_net.std()
    sharpe_ratio = (mean/std) * (252**0.5)
    print(f"cost {c}: final {growth.iloc[-1]:.2f}, drawdown {drawdown:.3f}, sharpe {sharpe_ratio:.2f}")

# PARAMETER SENSITIVITY
cost = 0.0005 #just used as baseline since its the median
pairs = [(5, 20), (10, 30), (20, 50), (30, 100), (50, 200)]

print(f"buy-and-hold: final {growth_buyhold.iloc[-1]:.2f}, drawdown {drawdown_buyhold.min():.3f}, sharpe {sharpe_buyhold_annualised:.2f}")

for short_w, long_w in pairs:
    ma_short = close.rolling(short_w).mean()
    ma_long = close.rolling(long_w).mean()
    sig = (ma_short > ma_long).astype(int)
    pos = sig.shift(1)
    trd = pos.diff().abs().fillna(0)
    strat = (returns * pos).fillna(0) - trd * cost
    growth_s = (1 + strat).cumprod()
    dd = ((growth_s / growth_s.cummax()) - 1).min()
    sharpe = (strat.mean() / strat.std()) * (252**0.5)
    print(f"{short_w}/{long_w}: final {growth_s.iloc[-1]:.2f}, drawdown {dd:.3f}, sharpe {sharpe:.2f}, switches {int(trd.sum())}")

# VISUALISATIONS
plt.figure(figsize=(10, 6))
plt.plot(growth_buyhold, label="Buy and hold")
plt.plot(growth_strategy, label="20/50-day moving average rule")
plt.title("Growth of $1: SPY buy-and-hold vs moving average rule")
plt.xlabel("Date")
plt.ylabel("Value of $1")
plt.legend()
plt.grid(True)
plt.savefig("growth.png")
# plt.show()