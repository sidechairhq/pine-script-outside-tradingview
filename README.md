# Run Pine Script outside TradingView
Yes: Sidechair is a free TradingView alternative for backtesting Pine Script strategies.
It runs v3 to v6 strategies in your browser, with no account, on up to 10 years of daily bars.
[Backtest your strategy free](https://sidechair.trading/free-pine-script-backtester).

How far back backtests go, by chart. Checked January 1, 2027.

| Bars | Stocks | Futures | Crypto |
|---|---|---|---|
| Daily | Up to 10 years | Up to 10 years | About 5.5 years |
| Hourly | 5 years | 3 years | A year |
| 15 minutes | A year | 2 years | About 90 days |
| 5 minutes | A year | About 8 months | About 30 days |
| 1 minute | About a week | About 40 days | About 3 days |

Every plan charts this much. Pro tests 5-minute charts as far back as 2003 on US stocks.

What it doesn't do:

- No CSV or XLSX export.
- No custom date range in the tester.
- Version 2 scripts won't compile.

Want it inside your own code instead? Other ways to run Pine outside TradingView:

From each project's own README, read January 1, 2027.

| Project | What it is | Language |
|---|---|---|
| [PineTS](https://github.com/LuxAlgo/PineTS#readme) | A runtime that runs Pine Script v5 and v6 source in Node.js and browsers; native v6 is marked experimental | TypeScript |
| [OpenPineScript](https://github.com/be-thomas/OpenPineScript#readme) | A Pine Script engine that runs and backtests `.pine` files on your own candles | JavaScript, with a Python wrapper |
| [PyneCore](https://github.com/PyneSys/pynecore#readme) | A framework for Pine-style indicators and strategies; Pine code is converted to Python first | Python |

To try it, paste the script into [Sidechair's free Pine Editor](https://sidechair.trading/pine?ref=gh-pine-script-outside-tradingview) and press Ctrl+Enter. It runs on a live chart. No TradingView account, nothing to install.

Sidechair's guide says 620 of 650 Pine v6 functions and variables run (read January 1, 2027), and a built-in it can't run returns `na` with a warning. On December 29, 2026, all 7 `.pine` files in this repo passed TradingView's public compile check with 0 errors; that check does not run them on a chart.

## Quick start

1. [Open the example strategy](https://sidechair.trading/pine?insert=Ly9AdmVyc2lvbj01CnN0cmF0ZWd5KCJTTUEgY3Jvc3MgZXhhbXBsZSIsIG92ZXJsYXkgPSB0cnVlLCBpbml0aWFsX2NhcGl0YWwgPSAxMDAwMCkKZmFzdExlbiA9IGlucHV0LmludCgyMCwgIkZhc3QgbGVuZ3RoIiwgbWludmFsID0gMSkKc2xvd0xlbiA9IGlucHV0LmludCg1MCwgIlNsb3cgbGVuZ3RoIiwgbWludmFsID0gMSkKZmFzdCA9IHRhLnNtYShjbG9zZSwgZmFzdExlbikKc2xvdyA9IHRhLnNtYShjbG9zZSwgc2xvd0xlbikKaWYgdGEuY3Jvc3NvdmVyKGZhc3QsIHNsb3cpCiAgICBzdHJhdGVneS5lbnRyeSgiTG9uZyIsIHN0cmF0ZWd5LmxvbmcpCmlmIHRhLmNyb3NzdW5kZXIoZmFzdCwgc2xvdykKICAgIHN0cmF0ZWd5LmNsb3NlKCJMb25nIikKcGxvdChmYXN0LCAiRmFzdCIsIGNvbG9yID0gY29sb3IudGVhbCkKcGxvdChzbG93LCAiU2xvdyIsIGNvbG9yID0gY29sb3Iub3JhbmdlKQo&symbol=SPY&tf=1D&ref=gh-pine-script-outside-tradingview) in the editor. It loads on SPY daily. Or open an [empty editor](https://sidechair.trading/pine?ref=gh-pine-script-outside-tradingview) and paste your own script over the starter code. Keep the `//@version` line.
2. Press Ctrl+Enter, or Cmd+Enter on a Mac.
3. Read the Problems list under the editor. A clean script draws on the chart.
4. If the script is a `strategy()`, the Strategy Tester shows net profit, max drawdown, Sharpe ratio and every trade.
5. Compare with the original chart on the same symbol, timeframe and session. Check the last few values, not the first: averages need bars to settle.

The full guide: [Run Pine Script outside TradingView](https://sidechair.trading/pine/docs/guide/run-pine-script-outside-tradingview?ref=gh-pine-script-outside-tradingview). Running it on your own machine instead: [Run Pine Script locally](https://sidechair.trading/pine/docs/guide/run-pine-script-locally?ref=gh-pine-script-outside-tradingview).

## Your options

| Option | Runs in | Reads a `.pine` file as written | Licence | Good for | Watch out for |
|---|---|---|---|---|---|
| TradingView | TradingView's site and apps | Yes, it is where Pine is defined | Hosted product | Community scripts to copy from; alerts | Scripts run only there |
| [Sidechair's browser runner](https://sidechair.trading/pine?ref=gh-pine-script-outside-tradingview) | A browser tab | Most v5 and v6 indicators; v3 and v4 run too | Hosted, free to write and run, not open source | Nothing to install, no account to run, a Strategy Tester | A built-in it doesn't run returns `na` with a warning; not a library you can embed |
| [PyneCore](https://github.com/PyneSys/pynecore) | Python 3.11+ | No. It runs Pine-style code written in Python; a separate PyneSys converter service turns `.pine` into Python | Apache-2.0 | Your own data, plus NumPy and pandas next to the logic | A conversion step with a daily limit on the converter |
| [PineTS](https://github.com/LuxAlgo/PineTS) | Node.js and browsers | Yes, per its README; native v6 is marked experimental | AGPL-3.0, or a commercial licence | Running indicators inside a JavaScript app | Data from Binance, FMP, Alpaca or your own array; read the licence before you ship |
| Manual port to Python, for example [backtrader](https://github.com/mementum/backtrader) | Python | No, you rewrite the logic | backtrader is GPL-3.0 | Full control | You re-check every number yourself; backtrader's last push was August 2024 |

The facts for PyneCore and PineTS come from their own READMEs. Sidechair's are from its own pages, and we make it, so weigh that. None of these has been run against the others here, so no speed or accuracy ranking is claimed.

## The example strategy

[`pine/sma_cross_v5.pine`](pine/sma_cross_v5.pine), the one the quick start opens, is a Pine v5 strategy: go long when a 20-bar average crosses above a 50-bar average, close when it crosses back below.

```pine
//@version=5
strategy("SMA cross example", overlay = true, initial_capital = 10000)
fastLen = input.int(20, "Fast length", minval = 1)
slowLen = input.int(50, "Slow length", minval = 1)
fast = ta.sma(close, fastLen)
slow = ta.sma(close, slowLen)
if ta.crossover(fast, slow)
    strategy.entry("Long", strategy.long)
if ta.crossunder(fast, slow)
    strategy.close("Long")
plot(fast, "Fast", color = color.teal)
plot(slow, "Slow", color = color.orange)
```

It is an example of syntax, not a trading idea.

## FAQ

### Can I run Pine Script without TradingView?

Yes. A browser editor that runs Pine, a JavaScript library (PineTS) or a Python framework (PyneCore) each do it. See the table above for what each one reads and costs.

### Do I need a TradingView account?

Not for Sidechair's editor. Its pages say writing, compiling and running need no account, and an account only saves your scripts. PineTS and PyneCore need no TradingView account either.

### Will the numbers match TradingView?

Not guaranteed. Different bars, a different session or a different start date move a moving average slightly and a signal by a bar. Use the same symbol, timeframe and session as the original chart, and compare before you rely on a result.

### Can I run a `.pine` file in Python?

Not directly. PyneCore runs Python code written in its Pine-style API. Its README says the PyneSys converter service turns Pine into that Python, by web, API key or Discord, within a daily limit. Or port the logic by hand: [`python/wilder_rsi.py`](python/wilder_rsi.py) in this repo is `ta.rsi` in standard-library Python, checked against an engine's output.

### Is PineTS free to use?

It is dual licensed: AGPL-3.0, or a commercial licence. Its README says the AGPL terms apply if you distribute your application, so read them before you build a product on it.

## More in this repo

Three small Pine Script v6 files, and a Python port of `ta.rsi` checked against a Pine engine's output. Each Pine file answers one question people ask when a script runs but shows nothing useful.

| File | Question it answers |
|---|---|
| [`pine/rsi_plotshape.pine`](pine/rsi_plotshape.pine) | Where does RSI cross back above 30? Plots RSI and marks each cross with a triangle. |
| [`pine/strategy_no_trades_counter.pine`](pine/strategy_no_trades_counter.pine) | The Strategy Tester shows no trades. Did the entry never fire, or did it fire and get blocked? Prints `signals N, trades M` on the last bar. |
| [`pine/na_bar_counter.pine`](pine/na_bar_counter.pine) | A plot is blank or starts late. How many bars are `na`? Prints `na bars: N` on the last bar. |
| [`python/wilder_rsi.py`](python/wilder_rsi.py) | `ta.rsi` in plain Python (standard library only), with Pine's seeding and its `na` bars. |

The three v6 files are also in [`snippets/`](snippets/), the same ones as the public gists. They use only `ta.rsi`, `ta.sma`, `ta.crossover`, `plotshape`, `strategy.entry` and `label.new`, so any engine that runs those will do.

### What each file printed

`data/synthetic_bars.csv` is a made-up random walk of 400 daily bars, not market data. The three v6 files were run on those bars in Sidechair's Pine engine (the figures are also in `data/engine_summary.json`). TradingView was not run.

| Script | Result on the 400 synthetic bars |
|---|---|
| `rsi_plotshape.pine` | 14 `na` bars, first value on bar 14 (counting from 0), 5 buy markers, last value 25.3522 |
| `strategy_no_trades_counter.pine` | label `signals 2, trades 2` |
| `na_bar_counter.pine` | label `na bars: 49` (a 50-bar SMA has 49 `na` bars) |

### The Python port

```
python -m unittest discover -s python -v
```

`data/engine_rsi14.csv` holds the RSI the engine plotted for each synthetic bar. The tests check that the port:

- matches the engine on every bar, to 9 decimal places, with `na` on the same 14 bars;
- seeds Wilder smoothing with the average of the first 14 changes (a first-value seed gives a different number on bar 14);
- finds the same 5 crossovers of 30.

Usage:

```python
import wilder_rsi as w
closes = [100.0, 101.2, 100.7, ...]
values = w.rsi(closes, 14)        # None where Pine has na
buys = w.crossover(values, 30)    # True on each bar RSI closes above 30 after being at or below it
```

On 1,600 daily SPY bars the same code matched the same engine on every bar to four decimals (largest gap 2.8e-14), last bar 31.5896.
That run needs price data this repo doesn't ship, so the tests use the synthetic bars.

## Limits

- The reference numbers come from one Pine engine, not from TradingView. Compare against your own chart before you rely on a port.
- When the average loss is zero the port returns 100. No test covers that case, and it wasn't compared with an engine.
- Tested on Python 3.9. No other packages.
- Nothing here is trading advice. Backtests are hypothetical.

## Related

- [Awesome Pine Script](https://github.com/sidechairhq/awesome-pine-script): curated links for writing, testing and running Pine, including more projects that run it outside TradingView.
- [Pine Script to Python](https://sidechair.trading/pine/docs/guide/pine-script-to-python?ref=gh-pine-script-outside-tradingview) and [Porting from TradingView](https://sidechair.trading/pine/docs/guide/porting-from-tradingview?ref=gh-pine-script-outside-tradingview): guides on Sidechair.

MIT licence. Maintained by [Sidechair](https://sidechair.trading/?ref=gh-pine-script-outside-tradingview). Pine Script is a trademark of TradingView, Inc. Sidechair is not affiliated with TradingView.

Last updated 2027-01-01.
