"""Minimal grpc stubs for Pyodide."""


class RpcError(Exception):
  def code(self):
    return self

  @property
  def name(self) -> str:
    return "unknown"
