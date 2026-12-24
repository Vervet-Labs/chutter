"""Chutter: shift-left attack-path analysis for cloud infrastructure."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("chutter")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "0.0.2"
