# Strategies per Asset Class (v274)

## Overview
Adaptive multi-factor confluence with regime-aware weights. All strategies incorporate prior indicators plus **Donchian Channels for breakout confirmation and trend persistence**, **Keltner Channel position for volatility-normalized strength**, **Bollinger %B for band positioning**, **Parabolic SAR for trailing stop confirmation**, **Aroon Oscillator for trend strength/freshness**, **Volume Profile POC proximity for value area alignment**, **Ease of Movement (EOM) for volume-price efficiency**, **CMF for accumulation/distribution**, **Force Index for price-volume strength**, **VPT for cumulative volume-price trend**, OBV trend for volume confirmation, RSI Divergence for confluence, VWAP distance for positioning, StochRSI, Williams %R, CCI, ADX, MFI, Supertrend, BBW, CMO. Paper-only educational framework.

### BTC
Conservative trend-following with high ADX threshold (>25 for strong trend), StochRSI confirmation (avoid extremes), Williams %R in neutral range, CCI positive, MFI confirmation (40-70), Supertrend alignment, Kumo thickness preference, **positive SAR direction with tight distance, positive Aroon Oscillator, close to Volume Profile POC, Donchian upper breakout or mid-channel, Keltner above middle, BB%B in 0.3-0.7, positive EOM/CMF/Force/VPT, positive OBV trend, no bearish RSI divergence, controlled VWAP distance**.

### ETH
Trend + funding rate awareness + relative strength to BTC, ADX/StochRSI/CCI/MFI filters, volume-price efficiency (EOM) and confirmation (CMF/Force), divergence filters, SAR/Aroon alignment, Donchian/Keltner/BB%B support.

### Major Alts
Momentum ranking with liquidity filter, ADX for persistence, StochRSI/Williams for entry timing, MFI for flow confirmation, EOM/CMF/VPT volume-price support, SAR/Aroon, channel alignment.

### Mid/Small Caps
High-vol breakout with ATR percentile filter, liquidity threshold, EOM and SAR/Aroon confirmation, Donchian breakout preference.

### DeFi
Narrative + on-chain proxies + stricter ADX/StochRSI/CCI/MFI/anomaly/EOM/CMF/Force/VPT/divergence/SAR/Aroon/BB%B controls.

See source strategies for parameter details. Always apply RiskGate.
