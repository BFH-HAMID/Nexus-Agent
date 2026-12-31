"""Trace Explorer — structured spans, waterfall rendering and anomaly hints."""

from .core import Span, Tracer, find_anomalies, render_waterfall

__all__ = ["Span", "Tracer", "find_anomalies", "render_waterfall"]
