import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

data = yf.download("SPY", start="2015-01-01")
print(data.head())
print(data.tail())

print(data.columns)

close = data["Close"]["SPY"]
print(close)

returns = close.pct_change()
print(returns)

moving_avg20 = returns.rolling(20).mean()
moving_avg50 = returns.rolling(50).mean()
print(moving_avg20)
print(moving_avg50)

signal = (moving_avg20 > moving_avg50).astype(int)
#print(signal.head(60))
print(signal.value_counts())

position = signal.shift(1)

#print(pd.concat([signal, position], axis=1, keys=["signal", "position"]).tail(50))

returns = returns.fillna(0)
strategy_returns = returns * position
print(strategy_returns.head())

strategy_returns = strategy_returns.fillna(0)
growth_strategy = (1 + strategy_returns).cumprod()
growth_buyhold = (1 + returns).cumprod()

print(growth_buyhold.tail(1))
print(growth_strategy.tail(1))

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

mean1 = returns.mean()
std1 = returns.std()
sharpe1 = mean1/std1
sharpe_buyhold_annualised = sharpe1 * (252**0.5)

mean2 = strategy_returns.mean()
std2 = strategy_returns.std()
sharpe2 = mean2/std2
sharpe_strategy_annualised = sharpe2 * (252**0.5)

print(sharpe_buyhold_annualised)
print(sharpe_strategy_annualised)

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