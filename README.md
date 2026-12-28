# pine-script-outside-tradingview

Three small Pine Script v6 files, and a Python port of `ta.rsi` that is checked against a Pine engine's output.
Each Pine file answers one question people ask when a script runs but shows nothing useful.

| File | Question it answers |
|---|---|
| [`pine/rsi_plotshape.pine`](pine/rsi_plotshape.pine) | Where does RSI cross back above 30? Plots RSI and marks each cross with a triangle. |
| [`pine/strategy_no_trades_counter.pine`](pine/strategy_no_trades_counter.pine) | The Strategy Tester shows no trades. Did the entry never fire, or did it fire and get blocked? Prints `signals N, trades M` on the last bar. |
| [`pine/na_bar_counter.pine`](pine/na_bar_counter.pine) | A plot is blank or starts late. How many bars are `na`? Prints `na bars: N` on the last bar. |
| [`python/wilder_rsi.py`](python/wilder_rsi.py) | `ta.rsi` in plain Python (standard library only), with Pine's seeding and its `na` bars. |

The three Pine files are also in [`snippets/`](snippets/), the same ones as the public gists.

## Run the Pine files

- **TradingView:** open the Pine Editor tab at the bottom of a chart, paste a file over the editor contents, press Add to chart.
- **A browser editor with no account:** https://sidechair.trading/pine?ref=gh-pine-outside
- **Libraries that run Pine on your machine:** [PineTS](https://github.com/LuxAlgo/PineTS) (JavaScript, AGPL-3.0; its README calls native v6 support experimental) and [PyneCore](https://github.com/PyneSys/pynecore) (Python, Apache-2.0; it runs scripts written in Python, and converting a `.pine` file is a separate service). These files were not run through either.

Any engine will do. The files use only `ta.rsi`, `ta.sma`, `ta.crossover`, `plotshape`, `strategy.entry` and `label.new`.

## What each file printed

`data/synthetic_bars.csv` is a made-up random walk of 400 daily bars, not market data. The three Pine files were run on those bars
in Sidechair's Pine engine (the figures are also in `data/engine_summary.json`). TradingView was not run.

| Script | Result on the 400 synthetic bars |
|---|---|
| `rsi_plotshape.pine` | 14 `na` bars, first value on bar 14 (counting from 0), 5 buy markers, last value 25.3522 |
| `strategy_no_trades_counter.pine` | label `signals 2, trades 2` |
| `na_bar_counter.pine` | label `na bars: 49` (a 50-bar SMA has 49 `na` bars) |

## The Python port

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

MIT licence.
