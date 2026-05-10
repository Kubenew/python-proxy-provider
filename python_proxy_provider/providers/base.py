from __future__ import annotations

import abc
from typing import Optional

from ..models import DynamicConfig
from ..events import EventBus


class ProviderBase(abc.ABC):
    name: str

    def __init__(self, bus: EventBus):
        self.bus = bus

    @abc.abstractmethod
    async def start(self) -> None:
        """Start provider loop and publish config updates."""

    @abc.abstractmethod
    async def stop(self) -> None:
        """Stop provider loop."""

    @abc.abstractmethod
    async def current_config(self) -> DynamicConfig:
        """Return latest config snapshot."""
