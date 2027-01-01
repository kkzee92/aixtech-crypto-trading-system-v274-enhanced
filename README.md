# aixtech-crypto-trading-system-v274-enhanced

**v274 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, **regime-adaptive dynamic weights**, adaptive confluence scoring (prior proxies + **Donchian Channel breakout/position + Keltner Channel position + Bollinger %B + Parabolic SAR + Aroon Oscillator + Volume Profile POC proximity + Ease of Movement (EOM) + refined CMF, Force Index, VPT + OBV trend, RSI Divergence, VWAP distance + StochRSI, Williams %R, CCI, ADX, MFI, Supertrend, BBW, CMO, Ichimoku Kumo, refined SMI, VW-MACD**), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, expanded context redaction, structured output validation, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v274

- **Adaptive multi-factor strategies**: Regime-aware dynamic weighted confluence scoring (trending vs ranging vs volatile adjustments using ATR percentile + ADX + StochRSI + Williams %R + CCI + Kumo thickness + BBW + MFI + **Donchian + Keltner + BB%B + SAR + Aroon + VP POC + EOM + CMF + Force Index + VPT + OBV + RSI Divergence + VWAP**), volatility-adjusted thresholds and size scaling, refined multi-horizon (all prior + **channel breakouts via Donchian, volatility-adjusted bands via Keltner, overbought/oversold via BB%B**).
- **New indicators/proxies**: Donchian Channels (upper/lower breakout and channel position for trend persistence), Keltner Channel position (distance to middle/upper for volatility-normalized strength), Bollinger %B (0-1 positioning within bands for mean-reversion or breakout confirmation).
- **Improved asset-class specialization**: Distinct adaptive parameters and weight profiles for BTC (conservative, high ADX/StochRSI/Williams confirmation + Supertrend/Kumo preference + MFI + positive CMF/Force/VPT/EOM/SAR/Aroon + Donchian breakout + Keltner above middle + BB%B mid-range + no bearish divergence + controlled VWAP/VP), ETH (funding + relative + ADX + StochRSI + CCI + CMF/Force/EOM/SAR/Aroon + Donchian/Keltner/BB%B), Alts (liquidity-ranked + ADX + StochRSI + Williams + CMF/VPT/EOM/SAR/Aroon + channels), Mid Caps (ATR breakout + liquidity + EOM/SAR/Aroon + Donchian), DeFi (higher controls + on-chain + ADX + CCI + StochRSI + CMF/Force/VPT/EOM/SAR/Aroon + BB%B).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds driven by ATR percentile, ADX, StochRSI extremes, Williams %R, CCI, Kumo thickness, BBW, **Donchian position, Keltner extremes, BB%B, SAR, Aroon, VP POC, EOM, CMF, Force Index, VPT, OBV trend, RSI divergence flags, VWAP deviations**; enhanced for trend, flow, volume-price strength, efficiency, channel alignment, and value; regime-aware size scaling and weight adjustment.
- **Strengthened zero-trust & data security**: Expanded redacted agent contexts (additional patterns for more exchange API formats like MEXC/BingX/Binance Futures, additional wallet/private key formats including more WIF variants and extended keys, refined high-entropy and mnemonic coverage, GitHub PAT patterns); no raw keys; deterministic risk gates with tighter StochRSI/Williams/CCI/ADX/MFI/Supertrend/BBW/CMO + **Donchian/Keltner/BB%B + SAR/Aroon/VP + EOM/CMF/Force/VPT/OBV/RSI-Div/VWAP** checks; HMAC-chained immutable audit logs with correlation IDs, strategy version, and expanded metadata + verification stub; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92 (anything-llm / paperclip / ARTEX inspired); structured signal validation; rate-limit and circuit-breaker stubs.
- **New utilities**: Enhanced context redactor (expanded patterns), stronger audit chaining with version tracking, new indicator integration stubs, improved signal schema validation.
- **Builds on**: v273, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source + prior + Donchian + Keltner + BB%B + SAR + Aroon + VP POC + EOM + CMF + Force + VPT + OBV + RSI Div + VWAP + StochRSI + Williams %R + CCI + ADX + MFI + Supertrend + BBW + CMO)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + regime-adaptive weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + StochRSI + Williams + CCI + ADX + MFI + Supertrend + BBW + CMO + prior filters + liquidity + Donchian + Keltner + BB%B + SAR + Aroon + VP + EOM + CMF + Force + VPT + OBV + RSI Div + VWAP + ...)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v274)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + Donchian/Keltner/BB%B + SAR/Aroon/VP + EOM/CMF/Force/VPT/OBV/RSI-Div/VWAP/StochRSI/Williams/ADX/MFI/Supertrend | All prior + Donchian, Keltner, BB%B, SAR, Aroon, VP POC, EOM, CMF, Force Index, VPT, OBV, RSI Divergence, VWAP, StochRSI, Williams %R, CCI, ADX, MFI, Supertrend, BBW, CMO, Kumo/SMI/VW-MACD | Lower        |
| ETH                  | Trend + funding + relative strength    | All prior + Donchian, Keltner, BB%B, SAR, Aroon, EOM, CMF, Force, StochRSI, CCI, ADX, MFI, Supertrend, CMO, BBW | Medium       |
| Major Alts           | Momentum + relative strength ranking   | All prior + Donchian, Keltner, BB%B, SAR, Aroon, EOM, CMF, VPT, StochRSI, Williams %R, ADX, MFI, Supertrend, BBW, CMO | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| All prior + Donchian, Keltner, BB%B, SAR, Aroon, EOM, CMF, Force, StochRSI, CCI, ADX, MFI, Supertrend, BBW, ATR percentile| Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                    | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy + Donchian + Keltner + BB%B + SAR + Aroon + EOM + CMF + Force + VPT + StochRSI + CCI + ADX + MFI + Supertrend + CMO + BBW | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation, structured output (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] StochRSI/Williams/CCI/ADX/MFI/Supertrend/BBW/CMO/Donchian/Keltner/BB%B/SAR/Aroon/VP/EOM/CMF/Force/VPT/OBV/RSI-Div/VWAP/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds
- [ ] Order-flow, CVD, ADX, MFI, StochRSI, Williams, CCI, Supertrend, BBW, CMO, Donchian, Keltner, BB%B, SAR, Aroon, EOM, CMF, Force, VPT, OBV, and divergence monitoring for anomalies

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
