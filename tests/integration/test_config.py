import pytest

from mcp_searxng.config import load_provider_config
from mcp_searxng.models import CONFIG_ERROR_CODE, MCPError


def test_load_provider_config_from_env(monkeypatch):
    monkeypatch.setenv("SEARXNG_INSTANCE_URL", "https://example.com")
    config = load_provider_config()
    assert str(config.instance_url) == "https://example.com/"


def test_load_provider_config_missing(monkeypatch):
    monkeypatch.delenv("SEARXNG_INSTANCE_URL", raising=False)
    with pytest.raises(MCPError) as excinfo:
        load_provider_config()
    assert excinfo.value.code == CONFIG_ERROR_CODE
