from __future__ import annotations

from typing import Any, Optional


class ReadableSpan:
  def __init__(
    self,
    name: str = "",
    attributes: Optional[dict[str, Any]] = None,
    parent: Optional["ReadableSpan"] = None,
    span_id: int = 0,
    trace_id: int = 0,
    start_time: Optional[int] = None,
    end_time: Optional[int] = None,
    status=None,
  ):
    self.name = name
    self.attributes = attributes or {}
    self.parent = parent
    self.span_id = span_id
    self.trace_id = trace_id
    self.start_time = start_time
    self.end_time = end_time
    self.status = status
    self.events = []
    self.links = []
    self.kind = None
    self.instrumentation_scope = None
    self.resource = None


class SpanProcessor:
  def on_start(self, span, parent_context=None) -> None:
    pass

  def on_end(self, span) -> None:
    pass

  def shutdown(self) -> None:
    pass

  def force_flush(self, timeout_millis: int = 30_000) -> bool:
    return True


class TracerProvider:
  def __init__(self):
    self._processors: list[SpanProcessor] = []

  def add_span_processor(self, processor: SpanProcessor) -> None:
    self._processors.append(processor)

  def get_tracer(self, name: str, version: str = "") -> Any:
    from opentelemetry.trace import Tracer

    return Tracer(name)

  def shutdown(self) -> None:
    for processor in self._processors:
      processor.shutdown()
