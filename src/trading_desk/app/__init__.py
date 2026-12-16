# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Application layer: the orchestrator and the composition root."""

from __future__ import annotations

from .composition import build_panel, build_pipeline
from .pipeline import TradingPipeline

__all__ = ["TradingPipeline", "build_panel", "build_pipeline"]
