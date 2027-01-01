# Cyber & Data Security Architecture (v274)

## Zero-Trust Principles
- No implicit trust for any agent, feed, or component.
- All inputs validated and sanitized.
- Credentials never exposed to analysis layers; use ContextRedactor.
- Immutable HMAC-chained audit logs with correlation IDs, strategy version tracking, and expanded metadata.

## AI-Agent Harness Isolation (inspired by zeekiankok92 patterns)
- Agents receive only fully redacted snapshots.
- Structured output validation before risk gate.
- Isolation boundaries between data ingestion, analysis, and execution.
- Expanded redaction for SSH private keys, Ethereum private key stubs, Solana/base58 keys, additional exchange API formats (Binance/Bybit/OKX/Kraken/Coinbase/KuCoin/Gate/Bitget/HTX/MEXC/BingX style + futures variants), refined JWT/Azure/K8s patterns, AWS secret variants, session tokens, Telegram bot tokens, Discord webhooks, hex private key variants, password patterns, mnemonic phrase stubs, session cookies, additional high-entropy base64, BTC address/key patterns, WIF keys, extended private keys (xprv), GitHub personal access tokens.

## Key Components
- **ContextRedactor**: Pattern-based redaction of secrets, keys, tokens, private keys with expanded coverage (v274 additions for MEXC/BingX, futures keys, more wallet formats, GitHub PATs).
- **AuditLogger**: HMAC chaining for tamper-evident logs with expanded metadata, version tracking, correlation IDs, and verification stub (v274).
- **RiskGate**: Deterministic hard rules including StochRSI extremes, Williams %R extremes, CCI extremes, ADX extremes, MFI extremes, Supertrend direction, BB Width extremes, CMO extremes, Kumo thickness, SMI, VW-MACD, ATR percentile, anomaly score, liquidity, **EOM, CMF, Force Index, VPT, OBV trend, VWAP distance, RSI divergence flags, Parabolic SAR direction, Aroon Oscillator, Volume Profile POC proximity, Donchian Channel position, Keltner Channel extremes, Bollinger %B**.
- Multi-layer kill switches (strategy, account, platform).
- Rate-limit and circuit-breaker stubs on external feeds.
- Volume-price efficiency, divergence, channel, and profile anomaly pre-filters.

## Recommendations
- Use secrets manager (not .env in prod).
- Trade-only API scopes.
- Regular secret scanning in CI.
- Dependency pinning and vulnerability scans.
- Encryption at rest for any state.
- Least-privilege and agent isolation per zeekiankok92 harness patterns.
- Monitor volume-price efficiency (EOM), divergences (CMF/Force/VPT), SAR/Aroon alignment, Volume Profile deviations, Donchian breakouts, Keltner band extremes, and BB%B as additional anomaly signals.
