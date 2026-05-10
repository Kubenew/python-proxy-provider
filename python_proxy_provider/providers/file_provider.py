from __future__ import annotations

import asyncio
import yaml
from watchfiles import awatch

from .base import ProviderBase
from ..events import ConfigEvent
from ..models import DynamicConfig


class FileProvider(ProviderBase):
    name = "file"

    def __init__(self, bus, path: str):
        super().__init__(bus)
        self.path = path
        self._running = False
        self._config = DynamicConfig()

    def _load(self) -> DynamicConfig:
        with open(self.path, "r", encoding="utf-8") as f:
            raw = yaml.safe_load(f) or {}
        return DynamicConfig.model_validate(raw)

    async def start(self) -> None:
        self._running = True
        self._config = self._load()
        await self.bus.publish(ConfigEvent(provider=self.name, config=self._config))

        async for _ in awatch(self.path):
            if not self._running:
                break
            try:
                self._config = self._load()
                await self.bus.publish(ConfigEvent(provider=self.name, config=self._config))
            except Exception:
                # ignore invalid config reloads
                continue

    async def stop(self) -> None:
        self._running = False

    async def current_config(self) -> DynamicConfig:
        return self._config
