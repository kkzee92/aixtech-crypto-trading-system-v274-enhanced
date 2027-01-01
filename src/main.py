"""Paper-mode entry point for the v274 trading information system."""

import argparse
from src.strategies.btc_trend import BTCTrendStrategy
from src.strategies.eth_trend import ETHTrendStrategy
from src.strategies.alts_momentum import AltsMomentumStrategy
from src.strategies.defi_narrative import DeFiNarrativeStrategy
from src.strategies.midcaps_breakout import MidCapsBreakoutStrategy
from src.risk.gate import RiskGate
from src.security.audit import AuditLogger
from src.security.redactor import ContextRedactor


STRATEGIES = {
    "btc_trend": BTCTrendStrategy,
    "eth_trend": ETHTrendStrategy,
    "alts_momentum": AltsMomentumStrategy,
    "defi_narrative": DeFiNarrativeStrategy,
    "midcaps_breakout": MidCapsBreakoutStrategy,
}


def main():
    parser = argparse.ArgumentParser(description="v274 Paper Crypto Trading Info System")
    parser.add_argument("--mode", default="paper", choices=["paper"])
    parser.add_argument("--strategy", default="btc_trend", choices=list(STRATEGIES.keys()))
    args = parser.parse_args()

    print(f"Starting paper mode with strategy: {args.strategy}")
    print("This is an educational/research framework only. No live trading.")

    strategy_cls = STRATEGIES[args.strategy]
    strategy = strategy_cls()
    risk_gate = RiskGate()
    audit = AuditLogger()
    redactor = ContextRedactor()

    # Example simulated snapshot with v274 fields
    sample_snapshot = {
        "close": 97000,
        "ema20": 96500,
        "ema50": 94500,
        "ema200": 87000,
        "rsi": 62,
        "stoch_rsi": 0.68,
        "williams_r": -35.0,
        "cci": 45.0,
        "adx": 28.5,
        "mfi": 58.0,
        "vortex_positive": 1.18,
        "vortex_negative": 0.82,
        "pivot_proximity": 0.006,
        "atr_percentile": 0.35,
        "kumo_thickness": 0.014,
        "kumo_breakout": True,
        "smi_refined": 18.0,
        "vw_macd": 9.2,
        "supertrend_direction": 1,  # 1 = up, -1 = down
        "supertrend_distance": 0.008,
        "bb_width": 0.045,
        "cmo": 25.0,
        "anomaly_score": 0.09,
        "regime": "trending",
        "liquidity_usd": 2_800_000,
        # prior + v274 additions
        "obv_trend": 1,
        "rsi_divergence": "none",
        "vwap_distance": 0.005,
        "cmf": 0.12,
        "force_index": 850.0,
        "vpt": 1.05,
        "eom": 0.015,
        "sar_direction": 1,
        "sar_distance": 0.009,
        "aroon_osc": 45.0,
        "vp_poc_proximity": 0.008,
        "donchian_breakout": True,
        "donchian_position": 0.75,
        "keltner_position": 0.65,
        "bb_percent_b": 0.55,
    }

    redacted = redactor.redact(sample_snapshot)
    print(f"Redacted snapshot keys: {list(redacted.keys())}")

    signal = strategy.generate_signal(sample_snapshot)
    print(f"Signal: {signal}")

    portfolio_state = {"current_heat": 0.03, "daily_pnl_pct": -0.001}
    market_context = {
        "anomaly_score": sample_snapshot["anomaly_score"],
        "atr_percentile": sample_snapshot["atr_percentile"],
        "stoch_rsi": sample_snapshot["stoch_rsi"],
        "williams_r": sample_snapshot["williams_r"],
        "cci": sample_snapshot["cci"],
        "adx": sample_snapshot["adx"],
        "mfi": sample_snapshot["mfi"],
        "kumo_thickness": sample_snapshot["kumo_thickness"],
        "smi_refined": sample_snapshot["smi_refined"],
        "supertrend_direction": sample_snapshot["supertrend_direction"],
        "bb_width": sample_snapshot["bb_width"],
        "cmo": sample_snapshot["cmo"],
        "liquidity_usd": sample_snapshot["liquidity_usd"],
        "obv_trend": sample_snapshot["obv_trend"],
        "rsi_divergence": sample_snapshot["rsi_divergence"],
        "vwap_distance": sample_snapshot["vwap_distance"],
        "cmf": sample_snapshot["cmf"],
        "force_index": sample_snapshot["force_index"],
        "vpt": sample_snapshot["vpt"],
        "eom": sample_snapshot["eom"],
        "sar_direction": sample_snapshot["sar_direction"],
        "sar_distance": sample_snapshot["sar_distance"],
        "aroon_osc": sample_snapshot["aroon_osc"],
        "vp_poc_proximity": sample_snapshot["vp_poc_proximity"],
        "donchian_breakout": sample_snapshot["donchian_breakout"],
        "donchian_position": sample_snapshot["donchian_position"],
        "keltner_position": sample_snapshot["keltner_position"],
        "bb_percent_b": sample_snapshot["bb_percent_b"],
        "regime": sample_snapshot["regime"],
    }

    approved, reasons = risk_gate.evaluate(signal, portfolio_state, market_context)
    print(f"Risk Gate Approved: {approved}")
    if reasons:
        print(f"Reasons: {reasons}")

    audit_entry = audit.log_event("signal_evaluated", {"signal": signal, "approved": approved, "reasons": reasons, "correlation_id": "demo-v274", "strategy_version": "v274"})
    print(f"Audit entry hash: {audit_entry['hash'][:16]}...")

    print("Paper simulation complete. Review docs/ for full architecture and security guidance.")


if __name__ == "__main__":
    main()
