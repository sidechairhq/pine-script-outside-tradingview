"""Checks wilder_rsi.rsi against the values a Pine engine printed for the same bars.

data/synthetic_bars.csv is a made-up random walk (no market data). data/engine_rsi14.csv holds what
rsi_plotshape.pine plotted on it: ta.rsi(close, 14), one row per bar, empty where the plot was na.
Run:  python -m unittest discover -s python -v   (from the repo root)
"""
import csv
import os
import unittest

import wilder_rsi as w

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "engine_rsi14.csv")


def load():
    with open(DATA) as fh:
        rows = list(csv.DictReader(fh))
    close = [float(r["close"]) for r in rows]
    engine = [float(r["rsi14"]) if r["rsi14"] != "" else None for r in rows]
    return close, engine


class WilderRsi(unittest.TestCase):
    def test_matches_engine_on_every_bar(self):
        close, engine = load()
        mine = w.rsi(close, 14)
        self.assertEqual(len(mine), len(engine))
        for i, (a, b) in enumerate(zip(mine, engine)):
            if b is None:
                self.assertIsNone(a, f"bar {i} should be na")
            else:
                self.assertAlmostEqual(a, b, places=9, msg=f"bar {i}")

    def test_na_bars_at_the_start(self):
        close, engine = load()
        mine = w.rsi(close, 14)
        self.assertEqual(sum(v is None for v in mine), 14)
        self.assertEqual(sum(v is None for v in engine), 14)
        self.assertIsNotNone(mine[14])

    def test_seed_is_the_mean_not_the_first_value(self):
        # Seeding with the first value (what ewm(adjust=False) does) gives a different number on the first bar.
        close, engine = load()
        ch = w.change(close)
        gains = [max(c, 0.0) for c in ch[1:]]
        losses = [max(-c, 0.0) for c in ch[1:]]

        def first_seed_rsi(n):
            u, d = gains[0], losses[0]
            for g, l in zip(gains[1:n], losses[1:n]):
                u, d = (u * (n - 1) + g) / n, (d * (n - 1) + l) / n
            return 100 - 100 / (1 + u / d)

        self.assertGreater(abs(first_seed_rsi(14) - engine[14]), 1e-3)

    def test_buy_markers_match_the_engine_count(self):
        close, engine = load()
        self.assertEqual(sum(w.crossover(w.rsi(close, 14), 30)), 5)
        self.assertEqual(sum(w.crossover(engine, 30)), 5)


if __name__ == "__main__":
    unittest.main()
