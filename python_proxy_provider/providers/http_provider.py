from __future__ import annotations

import asyncio
import httpx

from .base import ProviderBase
from ..events import ConfigEvent
from ..models import DynamicConfig


class HttpProvider(ProviderBase):
    name = "http"

    def __init__(self, bus, url: str, interval_seconds: int = 5):
        super().__init__(bus)
        self.url = url
        self.interval_seconds = interval_seconds
        self._running = False
        self._config = DynamicConfig()

    async def start(self) -> None:
        self._running = True
        while self._running:
            try:
                async with httpx.AsyncClient(timeout=10) as client:
                    r = await client.get(self.url)
                    r.raise_for_status()
                    data = r.json()
                    self._config = DynamicConfig.model_validate(data)
                    await self.bus.publish(ConfigEvent(provider=self.name, config=self._config))
            except Exception:
                pass

            await asyncio.sleep(self.interval_seconds)

    async def stop(self) -> None:
        self._running = False

    async def current_config(self) -> DynamicConfig:
        return self._config
