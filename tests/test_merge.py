from python_proxy_provider.models import DynamicConfig, Router, Service, Server


def test_merge_configs():
    a = DynamicConfig(
        routers={"r1": Router(rule="Host(`a`)", service="s1")},
        services={"s1": Service(servers=[Server(url="http://1")])},
    )
    b = DynamicConfig(
        routers={"r2": Router(rule="Host(`b`)", service="s2")},
        services={"s2": Service(servers=[Server(url="http://2")])},
    )

    merged = a.merge(b)
    assert "r1" in merged.routers
    assert "r2" in merged.routers
    assert "s1" in merged.services
    assert "s2" in merged.services
