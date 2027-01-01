"""Mid/Small Caps high-vol breakout strategy (v274)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class MidCapsBreakoutStrategy(BaseStrategy):
    """High-volatility breakout with liquidity filter, ATR percentile, SAR/Aroon, Donchian, and volume-price confirmation."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        adx = market_snapshot.get("adx", 15.0)
        atr_pct = market_snapshot.get("atr_percentile", 0.5)
        liquidity = market_snapshot.get("liquidity_usd", 0)
        eom = market_snapshot.get("eom", 0.0)
        sar_dir = market_snapshot.get("sar_direction", 0)
        aroon_osc = market_snapshot.get("aroon_osc", 0.0)
        anomaly = market_snapshot.get("anomaly_score", 0.1)
        donchian_breakout = market_snapshot.get("donchian_breakout", False)

        action = "hold"
        confidence = 0.3
        if adx > 16 and atr_pct > 0.4 and atr_pct < 0.8 and liquidity > 200_000 and eom > 0.002 and sar_dir == 1 and aroon_osc > 20 and anomaly < 0.2 and donchian_breakout:
            action = "buy"
            confidence = 0.55

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.006,
            "rationale": "Mid/Small Caps breakout with ATR percentile, liquidity, EOM, SAR/Aroon, Donchian confirmation (paper stub).",
            "metadata": {"adx": adx, "atr_percentile": atr_pct, "eom": eom, "sar_direction": sar_dir, "aroon_osc": aroon_osc, "donchian_breakout": donchian_breakout, "version": "v274"},
        }
