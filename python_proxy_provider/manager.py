from __future__ import annotations

import asyncio
from typing import Dict, List

from .events import EventBus, ConfigEvent
from .models import DynamicConfig
from .providers.base import ProviderBase


class ProviderManager:
    def __init__(self, providers: List[ProviderBase]):
        self.providers = providers
        self.bus = providers[0].bus if providers else EventBus()
        self._configs: Dict[str, DynamicConfig] = {}
        self._merged = DynamicConfig()

    def merged_config(self) -> DynamicConfig:
        return self._merged

    def _recompute(self):
        merged = DynamicConfig()
        for cfg in self._configs.values():
            merged = merged.merge(cfg)
        self._merged = merged

    async def start_all(self):
        for p in self.providers:
            asyncio.create_task(p.start())

    async def run_merge_loop(self):
        async for event in self.bus.subscribe():
            self._configs[event.provider] = event.config
            self._recompute()
