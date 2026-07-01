from __future__ import annotations

from enum import Enum
from typing import Any, Optional


class StatusCode(Enum):
    UNSET = 0
    OK = 1
    ERROR = 2


class Status:
    def __init__(self, status_code: StatusCode = StatusCode.UNSET, description: str = ""):
        self.status_code = status_code
        self.description = description


class Span:
    def __init__(self, name: str = ""):
        self.name = name
        self._attributes: dict[str, Any] = {}
        self._status = Status()

    def set_attribute(self, key: str, value: Any) -> None:
        self._attributes[key] = value

    def set_status(self, status: Status) -> None:
        self._status = status

    def end(self) -> None:
        pass

    def is_recording(self) -> bool:
        return False

    def get_span_context(self):
        return _SpanContext()


class _SpanContext:
    trace_id = 0
    span_id = 0
    is_valid = False


class Tracer:
    def __init__(self, name: str = ""):
        self.name = name

    def start_span(self, name: str, context=None, **kwargs) -> Span:
        return Span(name)

    def start_as_current_span(self, name: str, **kwargs):
        return _SpanContextManager(Span(name))


class _SpanContextManager:
    def __init__(self, span: Span):
        self._span = span

    def __enter__(self) -> Span:
        return self._span

    def __exit__(self, *args) -> None:
        self._span.end()


_provider: Optional["TracerProvider"] = None


def get_tracer(name: str, version: str = "") -> Tracer:
    return Tracer(name)


def set_tracer_provider(provider) -> None:
    global _provider
    _provider = provider


def get_tracer_provider():
    global _provider
    if _provider is None:
        from opentelemetry.sdk.trace import TracerProvider

        _provider = TracerProvider()
    return _provider
