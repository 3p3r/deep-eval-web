from __future__ import annotations

from typing import Optional

from opentelemetry.sdk.trace.export import SpanExporter, SpanExportResult


class OTLPSpanExporter(SpanExporter):
  def __init__(
    self,
    endpoint: Optional[str] = None,
    headers: Optional[dict[str, str]] = None,
    timeout: Optional[int] = None,
    **kwargs,
  ):
    self.endpoint = endpoint
    self.headers = headers or {}

  def export(self, spans):
    return SpanExportResult.SUCCESS
