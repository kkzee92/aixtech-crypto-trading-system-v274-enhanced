"""DeFi narrative strategy (v274)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    """Technical + on-chain narrative with stricter controls and StochRSI/CCI/ADX/MFI + EOM/CMF/Force/VPT + SAR/Aroon + BB%B."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        adx = market_snapshot.get("adx", 15.0)
        mfi = market_snapshot.get("mfi", 50.0)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        cci = market_snapshot.get("cci", 0.0)
        anomaly = market_snapshot.get("anomaly_score", 0.1)
        obv_trend = market_snapshot.get("obv_trend", 0)
        rsi_div = market_snapshot.get("rsi_divergence", "none")
        cmf = market_snapshot.get("cmf", 0.0)
        force_index = market_snapshot.get("force_index", 0.0)
        vpt = market_snapshot.get("vpt", 1.0)
        eom = market_snapshot.get("eom", 0.0)
        sar_dir = market_snapshot.get("sar_direction", 0)
        aroon_osc = market_snapshot.get("aroon_osc", 0.0)
        bb_pct_b = market_snapshot.get("bb_percent_b", 0.5)

        action = "hold"
        confidence = 0.35
        if adx > 20 and 40 < mfi < 70 and 0.2 < stoch_rsi < 0.75 and cci > -30 and anomaly < 0.15 and obv_trend >= 0 and rsi_div != "bearish" and cmf > 0.02 and force_index > 0 and vpt > 0.98 and eom > 0 and sar_dir == 1 and aroon_osc > 10 and 0.2 < bb_pct_b < 0.8:
            action = "buy"
            confidence = 0.58

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.008,
            "rationale": "DeFi with StochRSI/CCI/ADX/MFI, anomaly, EOM/CMF/Force/VPT + SAR/Aroon + BB%B, and divergence controls (paper stub).",
            "metadata": {"adx": adx, "mfi": mfi, "stoch_rsi": stoch_rsi, "cci": cci, "obv_trend": obv_trend, "cmf": cmf, "force_index": force_index, "vpt": vpt, "eom": eom, "sar_direction": sar_dir, "aroon_osc": aroon_osc, "bb_percent_b": bb_pct_b, "version": "v274"},
        }
