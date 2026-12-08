from pathlib import Path

parts = (
    "1) 06:00 UTC: sample SOL/USD via CoinGecko and Pyth,",
    "2) join Helius transfers to Jupiter quotes,",
    "3) append LunarCrush mood; timestamp each observation,",
    "4) reject stale (>90s) or incomplete samples; retry twice,",
    "5) DuckDB derives ATR14 and volume/flow z-scores,",
    "6) investigate price >2 ATR, volume z>2, or sentiment +20 on 2x volume,",
    "7) Llama 3.1 summarizes evidence, never values; fallback marks raw metrics unreviewed,",
    "8) Slack receives JSON/chart; dedupe six hours; page on feed failure or 3 aligned signals,",
    "9) log omissions; Sunday 09:00 UTC digest."
)

entry = " ".join(parts)
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
