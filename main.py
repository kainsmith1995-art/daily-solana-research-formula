from pathlib import Path

entry = """06:00 UTC Airflow fetches CoinGecko/Pyth SOL-USD, Helius RPC (5-min SOL/USDC flows+whales), Jupiter quotes, and LunarCrush sentiment. Reject stale/conflicting feeds; retry twice, then page. DuckDB computes 24h return, ATR14, volume and flow z-scores. Alert only when price >2 ATR, volume z>2, and flows agree (z>1.5), or sentiment moves >20 points with 2x volume. Ollama Llama 3.1 summarizes linked evidence, never values. Post JSON+chart to Slack; PagerDuty only for three-signal alignment or feed failure. Redis fingerprints suppress repeats 6h. Log cost/missing fields; send a 09:00 digest on quiet Sundays."""
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
