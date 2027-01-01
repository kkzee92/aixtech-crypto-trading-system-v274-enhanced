"""Alts momentum strategy (v274)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    """Momentum ranking with liquidity filter and StochRSI/Williams/ADX/MFI + EOM/CMF/VPT + SAR/Aroon + channels."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        adx = market_snapshot.get("adx", 18.0)
        mfi = market_snapshot.get("mfi", 55.0)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        williams_r = market_snapshot.get("williams_r", -50.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)
        obv_trend = market_snapshot.get("obv_trend", 0)
        cmf = market_snapshot.get("cmf", 0.0)
        vpt = market_snapshot.get("vpt", 1.0)
        eom = market_snapshot.get("eom", 0.0)
        sar_dir = market_snapshot.get("sar_direction", 0)
        aroon_osc = market_snapshot.get("aroon_osc", 0.0)
        donchian_pos = market_snapshot.get("donchian_position", 0.5)
        bb_pct_b = market_snapshot.get("bb_percent_b", 0.5)

        action = "hold"
        confidence = 0.4
        if adx > 18 and 45 < mfi < 75 and 0.3 < stoch_rsi < 0.8 and -70 < williams_r < -20 and liquidity > 500_000 and obv_trend >= 0 and cmf > 0 and vpt > 0.99 and eom > 0 and sar_dir == 1 and aroon_osc > 5 and donchian_pos > 0.4 and bb_pct_b < 0.85:
            action = "buy"
            confidence = 0.63

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.01,
            "rationale": "Alts momentum with StochRSI/Williams/ADX/MFI, liquidity, EOM/CMF/VPT + SAR/Aroon + Donchian/BB%B filter (paper stub).",
            "metadata": {"adx": adx, "mfi": mfi, "stoch_rsi": stoch_rsi, "williams_r": williams_r, "obv_trend": obv_trend, "cmf": cmf, "vpt": vpt, "eom": eom, "sar_direction": sar_dir, "aroon_osc": aroon_osc, "donchian_position": donchian_pos, "bb_percent_b": bb_pct_b, "version": "v274"},
        }
