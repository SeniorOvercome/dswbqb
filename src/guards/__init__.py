# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""
Risk and compliance guardrails for IDX market regulations (PPK, FCA, Suspensions).
"""

from src.guards.ppk_fca_guard import evaluate_ticker_hazard, filter_safe_universe

__all__ = ["evaluate_ticker_hazard", "filter_safe_universe"]
