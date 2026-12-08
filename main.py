from pathlib import Path

entry = """06:00 UTC: Airflow fetches CoinGecko/Pyth SOL-USD, Helius RPC (SOL/USDC flows+whales), Jupiter quotes, LunarCrush sentiment. Normalize timestamps; reject >90s-old or conflicting data, retry twice, then page. DuckDB calculates ATR14, volume and flow z-scores. Trigger when price >2 ATR, volume z>2, flows agree (z>1.5), or sentiment shifts >20 points on 2x volume. Ollama Llama 3.1 summarizes metrics, never values; fallback posts raw metrics labeled unreviewed. Redis fingerprints 6h; log missing fields; post JSON+chart to Slack. PagerDuty on 3-signal alignment/feed failure; Sunday 09:00 digest."""
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
