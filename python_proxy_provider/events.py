from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import AsyncIterator, Optional

from .models import DynamicConfig


@dataclass
class ConfigEvent:
    provider: str
    config: DynamicConfig


class EventBus:
    def __init__(self):
        self._queue: asyncio.Queue[ConfigEvent] = asyncio.Queue()

    async def publish(self, event: ConfigEvent):
        await self._queue.put(event)

    async def subscribe(self) -> AsyncIterator[ConfigEvent]:
        while True:
            event = await self._queue.get()
            yield event
