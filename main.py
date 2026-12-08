from pathlib import Path

entry = """06:00 UTC Airflow fetches CoinGecko/Pyth SOL-USD, Helius RPC (SOL/USDC flows+whales), Jupiter quotes, and LunarCrush sentiment. Reject data older 90s or conflicts; retry twice, page on failure. DuckDB computes ATR14, volume and flow z-scores. Alert when price >2 ATR, volume z>2, and flows agree (z>1.5), or sentiment moves >20 points with 2x volume. Ollama Llama 3.1 summarizes evidence, never values; if unavailable, post raw metrics marked unreviewed. Post JSON+chart to Slack; PagerDuty only for three-signal alignment or feed failure. Redis fingerprints suppress repeats 6h. Log missing fields; send a 09:00 digest Sundays."""
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
