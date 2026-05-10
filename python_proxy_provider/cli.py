from __future__ import annotations

import asyncio
import json
import typer

from .events import EventBus
from .manager import ProviderManager
from .providers.file_provider import FileProvider
from .providers.http_provider import HttpProvider

app = typer.Typer(help="python-proxy-provider - dynamic config provider framework")


@app.command()
def run(
    file: str = typer.Option(None, "--file", help="Path to YAML config file"),
    http: str = typer.Option(None, "--http", help="URL returning JSON config"),
):
    if not file and not http:
        raise typer.BadParameter("You must specify at least --file or --http provider.")

    bus = EventBus()
    providers = []

    if file:
        providers.append(FileProvider(bus, path=file))

    if http:
        providers.append(HttpProvider(bus, url=http, interval_seconds=5))

    manager = ProviderManager(providers)

    async def printer():
        last = None
        while True:
            cfg = manager.merged_config().model_dump()
            text = json.dumps(cfg, indent=2, sort_keys=True)
            if text != last:
                print("\n=== MERGED CONFIG UPDATED ===")
                print(text)
                last = text
            await asyncio.sleep(1)

    async def main():
        await manager.start_all()
        asyncio.create_task(printer())
        await manager.run_merge_loop()

    asyncio.run(main())


if __name__ == "__main__":
    app()
