# python-proxy-provider

A Traefik-like **provider framework** for dynamic proxy configuration in Python.

This project is not a full reverse proxy by itself.
It is a provider engine that watches multiple sources (files, HTTP APIs, Docker, Consul, etc.)
and produces a normalized routing configuration.

## Use cases
- Build a Python Traefik-like router
- Build an edge gateway that reloads routes dynamically
- Implement Kubernetes/Docker providers in Python
- Provide unified routing config for multiple systems

## Features (MVP)
- Provider plugin interface (`ProviderBase`)
- Provider manager (loads providers + merges configs)
- File provider (watches YAML changes live)
- HTTP provider (fetches JSON routes periodically)
- Event bus for config updates
- CLI demo that prints live merged config

## Quickstart

### Install (dev)
```bash
pip install -e .
```

### Run demo
```bash
proxy-provider run --file examples/routes.yml
```

Then edit `examples/routes.yml` and see live reload output.

## Roadmap
- Docker provider (watch containers)
- Consul provider
- Kubernetes provider
- Plugin discovery via entry_points
- Conflict resolution policies
- Distributed config cache
