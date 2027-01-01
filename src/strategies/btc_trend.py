"""BTC multi-horizon adaptive trend strategy (v274)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Conservative multi-factor trend following for Bitcoin with regime-adaptive weights, Donchian/Keltner/BB%B + Parabolic SAR, Aroon Oscillator, Volume Profile POC proximity + prior EOM/CMF/Force/VPT/OBV/RSI-Div/VWAP/StochRSI etc."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        williams_r = market_snapshot.get("williams_r", -50.0)
        cci = market_snapshot.get("cci", 0.0)
        adx = market_snapshot.get("adx", 20.0)
        mfi = market_snapshot.get("mfi", 50.0)
        vortex_pos = market_snapshot.get("vortex_positive", 1.0)
        vortex_neg = market_snapshot.get("vortex_negative", 1.0)
        pivot_prox = market_snapshot.get("pivot_proximity", 0.02)
        atr_pct = market_snapshot.get("atr_percentile", 0.5)
        kumo_thickness = market_snapshot.get("kumo_thickness", 0.01)
        kumo_breakout = market_snapshot.get("kumo_breakout", False)
        smi = market_snapshot.get("smi_refined", 0.0)
        vw_macd = market_snapshot.get("vw_macd", 0.0)
        st_dir = market_snapshot.get("supertrend_direction", 0)
        st_dist = market_snapshot.get("supertrend_distance", 0.02)
        bbw = market_snapshot.get("bb_width", 0.05)
        cmo = market_snapshot.get("cmo", 0.0)
        anomaly = market_snapshot.get("anomaly_score", 0)
        regime = market_snapshot.get("regime", "unknown")
        # prior + v274
        obv_trend = market_snapshot.get("obv_trend", 0)
        rsi_div = market_snapshot.get("rsi_divergence", "none")
        vwap_dist = market_snapshot.get("vwap_distance", 0.0)
        cmf = market_snapshot.get("cmf", 0.0)
        force_index = market_snapshot.get("force_index", 0.0)
        vpt = market_snapshot.get("vpt", 1.0)
        eom = market_snapshot.get("eom", 0.0)
        sar_dir = market_snapshot.get("sar_direction", 0)
        sar_dist = market_snapshot.get("sar_distance", 0.02)
        aroon_osc = market_snapshot.get("aroon_osc", 0.0)
        vp_poc_prox = market_snapshot.get("vp_poc_proximity", 0.03)
        donchian_breakout = market_snapshot.get("donchian_breakout", False)
        donchian_pos = market_snapshot.get("donchian_position", 0.5)
        keltner_pos = market_snapshot.get("keltner_position", 0.5)
        bb_pct_b = market_snapshot.get("bb_percent_b", 0.5)

        # Multi-horizon alignment with new proxies including Donchian/Keltner/BB%B + SAR/Aroon/VP
        trend_aligned = (ema20 > ema50 > ema200 and kumo_breakout and kumo_thickness > 0.005
                         and st_dir == 1 and st_dist < 0.015 and 0.02 < bbw < 0.08
                         and adx > 22 and 35 < mfi < 75
                         and 0.2 < stoch_rsi < 0.8 and -80 < williams_r < -20 and cci > 0
                         and vortex_pos > 1.05 and vortex_neg < 0.95 and pivot_prox < 0.015
                         and smi > 0 and vw_macd > 0 and cmo > 10
                         and obv_trend >= 0 and rsi_div != "bearish" and abs(vwap_dist) < 0.04
                         and cmf > 0.05 and force_index > 0 and vpt > 0.98 and eom > 0.005
                         and sar_dir == 1 and sar_dist < 0.02 and aroon_osc > 15 and abs(vp_poc_prox) < 0.04
                         and (donchian_breakout or donchian_pos > 0.6) and keltner_pos > 0.4 and 0.25 < bb_pct_b < 0.75)
        momentum_ok = (40 < rsi < 75 and smi > -20 and vw_macd > -5 and cmo > -30 and 30 < mfi < 80
                       and 0.15 < stoch_rsi < 0.85 and -90 < williams_r < -10 and abs(cci) < 150
                       and cmf > -0.1 and force_index > -500 and eom > -0.01 and aroon_osc > -30
                       and bb_pct_b < 0.85)
        strength_ok = atr_pct < 0.75 and adx > 18
        vol_ok = kumo_thickness > 0.003 and bbw > 0.015

        confidence = 0.0
        action = "hold"
        size_hint = 0.0
        rationale = "No strong confluence."

        if trend_aligned and momentum_ok and strength_ok and anomaly < 0.2 and vol_ok:
            action = "buy"
            base_conf = 0.5 + (kumo_thickness * 20) + (smi / 200) + (vw_macd / 100) + (cmo / 300) + (st_dir * 0.1) + (adx / 400) + ((mfi - 50) / 500)
            base_conf += ((vortex_pos - 1.0) * 0.4) - ((vortex_neg - 1.0) * 0.3)
            base_conf += (stoch_rsi - 0.5) * 0.15 + ((williams_r + 50) / 500) + (cci / 400)
            # Volume-price and divergence boosts including EOM + new channels
            if obv_trend == 1:
                base_conf *= 1.05
            if rsi_div == "bullish":
                base_conf *= 1.08
            if abs(vwap_dist) < 0.01:
                base_conf *= 1.03
            if cmf > 0.1:
                base_conf *= 1.06
            if force_index > 500:
                base_conf *= 1.04
            if vpt > 1.02:
                base_conf *= 1.03
            if eom > 0.01:
                base_conf *= 1.05
            if sar_dir == 1 and sar_dist < 0.01:
                base_conf *= 1.04
            if aroon_osc > 50:
                base_conf *= 1.06
            if abs(vp_poc_prox) < 0.01:
                base_conf *= 1.03
            if donchian_breakout:
                base_conf *= 1.07
            if keltner_pos > 0.7:
                base_conf *= 1.04
            if 0.4 < bb_pct_b < 0.6:
                base_conf *= 1.02

            # BBW adjustment
            if bbw > 0.1:
                base_conf *= 0.8
            elif bbw < 0.025:
                base_conf *= 0.85

            # ATR + ADX + Kumo + Supertrend + StochRSI + SAR + channels regime adjustment
            if atr_pct > 0.7 or kumo_thickness < 0.004 or st_dir != 1 or adx < 20 or stoch_rsi > 0.85 or sar_dir != 1 or bb_pct_b > 0.9:
                base_conf *= 0.7
            elif atr_pct < 0.3 and adx > 25 and 0.4 < stoch_rsi < 0.7 and aroon_osc > 40 and keltner_pos > 0.5:
                base_conf *= 1.05

            if regime == "ranging":
                base_conf *= 0.55
            elif regime == "volatile":
                base_conf *= 0.65
            elif regime == "trending":
                base_conf *= 1.08

            confidence = min(0.95, max(0.0, base_conf))
            size_hint = 0.025 if regime == "trending" and atr_pct < 0.6 and kumo_thickness > 0.008 and st_dir == 1 and adx > 25 and 0.3 < stoch_rsi < 0.75 and obv_trend == 1 and cmf > 0.05 and eom > 0.005 and sar_dir == 1 and aroon_osc > 30 and donchian_breakout else 0.008
            rationale = "Multi-horizon trend alignment with Donchian/Keltner/BB%B + SAR/Aroon/VP-POC + EOM/CMF/Force/VPT + OBV/RSI-Div/VWAP + StochRSI/Williams/CCI + ADX/MFI + Supertrend/BBW/CMO + Kumo/SMI/VW-MACD + prior proxies and regime-adaptive weights."
        elif rsi > 80 or smi < -40 or vw_macd < -10 or cmo < -40 or st_dir == -1 or not kumo_breakout or kumo_thickness < 0.002 or bbw > 0.12 or atr_pct > 0.9 or adx < 15 or mfi > 85 or mfi < 20 or stoch_rsi > 0.95 or williams_r > -5 or cci < -100 or obv_trend == -1 or rsi_div == "bearish" or cmf < -0.15 or force_index < -1000 or eom < -0.02 or sar_dir == -1 or aroon_osc < -50 or bb_pct_b > 0.95 or keltner_pos < 0.1:
            action = "sell"
            confidence = 0.7
            size_hint = 0.012
            rationale = "Overbought, weak ADX/Supertrend/Kumo/SAR, negative CMO/SMI/VW-MACD/MFI/StochRSI/Williams/CCI/Aroon, extreme BBW/BB%B/Keltner, extreme volatility, negative OBV/CMF/Force/EOM, or bearish divergence."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {
                "trend_aligned": trend_aligned,
                "stoch_rsi": stoch_rsi,
                "williams_r": williams_r,
                "cci": cci,
                "adx": adx,
                "mfi": mfi,
                "kumo_thickness": kumo_thickness,
                "kumo_breakout": kumo_breakout,
                "supertrend_direction": st_dir,
                "bb_width": bbw,
                "cmo": cmo,
                "smi_refined": smi,
                "vw_macd": vw_macd,
                "vortex_positive": vortex_pos,
                "atr_percentile": atr_pct,
                "regime": regime,
                "obv_trend": obv_trend,
                "rsi_divergence": rsi_div,
                "vwap_distance": vwap_dist,
                "cmf": cmf,
                "force_index": force_index,
                "vpt": vpt,
                "eom": eom,
                "sar_direction": sar_dir,
                "sar_distance": sar_dist,
                "aroon_osc": aroon_osc,
                "vp_poc_proximity": vp_poc_prox,
                "donchian_breakout": donchian_breakout,
                "donchian_position": donchian_pos,
                "keltner_position": keltner_pos,
                "bb_percent_b": bb_pct_b,
                "version": "v274",
            },
        }
