"""Deterministic risk gate for v274."""

from typing import Any, Dict, List, Tuple


class RiskGate:
    """Hard-coded risk rules. No ML or adaptive overrides."""

    def evaluate(self, signal: Dict[str, Any], portfolio: Dict[str, Any], market: Dict[str, Any]) -> Tuple[bool, List[str]]:
        reasons = []
        approved = True

        if signal.get("confidence", 0) < 0.4:
            reasons.append("Low confidence")
            approved = False

        if market.get("anomaly_score", 0) > 0.25:
            reasons.append("High anomaly score")
            approved = False

        if market.get("atr_percentile", 0.5) > 0.85:
            reasons.append("Extreme volatility (ATR percentile)")
            approved = False

        if market.get("adx", 20) < 15 and signal.get("action") == "buy":
            reasons.append("Weak trend strength (low ADX) on buy")
            approved = False

        if market.get("stoch_rsi", 0.5) > 0.9 or market.get("stoch_rsi", 0.5) < 0.1:
            reasons.append("Extreme StochRSI")
            approved = False

        if market.get("williams_r", -50) > -10 or market.get("williams_r", -50) < -90:
            reasons.append("Extreme Williams %R")
            approved = False

        if abs(market.get("cci", 0)) > 150 and signal.get("action") == "buy":
            reasons.append("Extreme CCI on buy signal")
            approved = False

        if market.get("mfi", 50) > 85 or market.get("mfi", 50) < 15:
            reasons.append("Extreme MFI")
            approved = False

        if market.get("kumo_thickness", 0.01) < 0.002:
            reasons.append("Thin Ichimoku Kumo — weak trend structure")
            approved = False

        if market.get("supertrend_direction", 0) == -1 and signal.get("action") == "buy":
            reasons.append("Supertrend down on buy signal")
            approved = False

        if market.get("bb_width", 0.05) > 0.15 or market.get("bb_width", 0.05) < 0.01:
            reasons.append("Extreme Bollinger Band Width")
            approved = False

        if abs(market.get("cmo", 0)) > 70 and signal.get("action") == "buy":
            reasons.append("Extreme CMO on buy signal")
            approved = False

        if abs(market.get("smi_refined", 0)) > 80 and signal.get("action") == "buy":
            reasons.append("Extreme SMI on buy signal")
            approved = False

        # v270 + v271 + v272 additions
        if market.get("obv_trend", 0) == -1 and signal.get("action") == "buy":
            reasons.append("Negative OBV trend on buy signal (volume divergence)")
            approved = False

        if abs(market.get("vwap_distance", 0)) > 0.05 and signal.get("action") == "buy" and market.get("regime") != "trending":
            reasons.append("Large VWAP distance on non-trending buy")
            approved = False

        if market.get("rsi_divergence") == "bearish" and signal.get("action") == "buy":
            reasons.append("Bearish RSI divergence on buy signal")
            approved = False

        if market.get("cmf", 0) < -0.1 and signal.get("action") == "buy":
            reasons.append("Negative CMF on buy signal (distribution)")
            approved = False

        if market.get("force_index", 0) < -500 and signal.get("action") == "buy":
            reasons.append("Negative Force Index on buy signal")
            approved = False

        if market.get("vpt", 1.0) < 0.95 and signal.get("action") == "buy":
            reasons.append("Weak VPT on buy signal")
            approved = False

        if market.get("eom", 0) < -0.015 and signal.get("action") == "buy":
            reasons.append("Negative Ease of Movement (EOM) on buy signal — inefficient upward move")
            approved = False

        # v273 additions: Parabolic SAR, Aroon, Volume Profile
        if market.get("sar_direction", 0) == -1 and signal.get("action") == "buy":
            reasons.append("Parabolic SAR down on buy signal")
            approved = False

        if market.get("aroon_osc", 0) < -40 and signal.get("action") == "buy":
            reasons.append("Negative Aroon Oscillator on buy signal — weak uptrend")
            approved = False

        if abs(market.get("vp_poc_proximity", 0)) > 0.06 and signal.get("action") == "buy" and market.get("regime") != "trending":
            reasons.append("Large distance from Volume Profile POC on non-trending buy")
            approved = False

        # v274 additions: Donchian, Keltner, BB%B
        if not market.get("donchian_breakout", False) and market.get("donchian_position", 0.5) < 0.3 and signal.get("action") == "buy":
            reasons.append("Weak Donchian position on buy signal — no breakout or mid-channel")
            approved = False

        if market.get("keltner_position", 0.5) < 0.2 and signal.get("action") == "buy":
            reasons.append("Below Keltner Channel middle on buy signal")
            approved = False

        if market.get("bb_percent_b", 0.5) > 0.92 or market.get("bb_percent_b", 0.5) < 0.08:
            reasons.append("Extreme Bollinger %B")
            approved = False

        if portfolio.get("current_heat", 0) > 0.15:
            reasons.append("Portfolio heat too high")
            approved = False

        if portfolio.get("daily_pnl_pct", 0) < -0.03:
            reasons.append("Daily loss limit approached")
            approved = False

        return approved, reasons
