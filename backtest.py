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

strategy_returns = returns * position
print(strategy_returns.head())

strategy_returns.dropna()
growth_strategy = (1 + strategy_returns).cumprod()
growth_buyhold = (1 + returns).cumprod()

print(growth_buyhold.tail(1))
print(growth_strategy.tail(1))

plt.figure(figsize=(10, 6))
plt.plot(growth_buyhold, label="Buy and hold")
plt.plot(growth_strategy, label="20/50-day moving average rule")
plt.title("Growth of $1: SPY buy-and-hold vs moving average rule")
plt.xlabel("Date")
plt.ylabel("Value of $1")
plt.legend()
plt.grid(True)
plt.savefig("growth.png")
plt.show()