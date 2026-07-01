from __future__ import annotations

from enum import Enum
from typing import Sequence

from opentelemetry.sdk.trace import ReadableSpan, SpanProcessor


class SpanExportResult(Enum):
  SUCCESS = 0
  FAILURE = 1


class SpanExporter:
  def export(self, spans: Sequence[ReadableSpan]) -> SpanExportResult:
    return SpanExportResult.SUCCESS

  def shutdown(self) -> None:
    pass

  def force_flush(self, timeout_millis: int = 30_000) -> bool:
    return True


class SimpleSpanProcessor(SpanProcessor):
  def __init__(self, exporter: SpanExporter):
    self._exporter = exporter

  def on_end(self, span) -> None:
    self._exporter.export([span])


class BatchSpanProcessor(SpanProcessor):
  def __init__(self, exporter: SpanExporter):
    self._exporter = exporter

  def on_end(self, span) -> None:
    self._exporter.export([span])

  def force_flush(self, timeout_millis: int = 30_000) -> bool:
    return self._exporter.force_flush(timeout_millis)
