from __future__ import annotations

from pydantic import BaseModel, Field
from typing import Dict, List, Optional


class Server(BaseModel):
    url: str


class Service(BaseModel):
    servers: List[Server] = Field(default_factory=list)


class Router(BaseModel):
    rule: str
    service: str


class DynamicConfig(BaseModel):
    routers: Dict[str, Router] = Field(default_factory=dict)
    services: Dict[str, Service] = Field(default_factory=dict)

    def merge(self, other: "DynamicConfig") -> "DynamicConfig":
        merged = DynamicConfig.model_validate(self.model_dump())
        merged.routers.update(other.routers)
        merged.services.update(other.services)
        return merged
