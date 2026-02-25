"""Network configuration for Splat Stack"""

from typing import Any

from pydantic import BaseModel, Field, field_validator
from .enums import ProxyType, BackendServerType

from .docker import DockerConfig
from .capabilities import CapabilityConfig


class NetworkConfig(BaseModel):
    """Configuration for the entire network."""

    name: str = Field(..., description="The name of the network.", examples=["splat-server"])
    docker: DockerConfig = Field(..., description="Configuration for Docker.")

    proxy: ProxyConfig = Field(..., description="Configuration for the proxy server.")
    servers: dict[str, "ServerConfig"] = Field(
        ..., description="A dictionary of backend servers, keyed by server name."
    )
    
    attributes: dict[str, Any] = Field(
        default_factory=dict,
        description="A dictionary of additional network-wide attributes that can be used for templating or other purposes.",
        examples=[{"friendly_name": "Splat Server"}],
    )


class ProxyConfig(BaseModel):
    """Configuration for the proxy server."""

    proxy_type: ProxyType = Field(..., description="The type of proxy server to use.", examples=["velocity"])
    port: int = Field(..., description="The port the proxy server will listen on.", examples=[25565])
    version: str | None = Field(
        None, description="The version of the proxy server to run. Defaults to latest.", examples=["1.20", "latest"]
    )
    attributes: dict[str, Any] = Field(
        default_factory=dict,
        description="A dictionary of proxy-specific attributes (e.g., version, plugins, etc.).",
        examples=[{"motd": "Welcome to the Splat Stack Proxy!", "max_players": 100}],
    )


class ServerConfig(BaseModel):
    """Configuration for a backend server."""

    server_type: BackendServerType = Field(
        ..., description="The type of backend server (e.g., paper, velocity, etc.).", examples=["paper", "purpur", "fabric"]
    )
    version: str = Field(
        ...,
        description="The version of Minecraft to run on the server. Can be a specific version (e.g., '1.19.2') or latest.",
    )
    loader_version: str | None = Field(
        None,
        description="The version ID of the server loader to use for paper, purpur, or fabric servers, defaults to latest if not specified.",
    )
    attributes: dict[str, Any] = Field(
        default_factory=dict,
        description="A dictionary of server-specific attributes (e.g., version, plugins, etc.).",
        examples=[{"difficulty": "normal", "pvp": True}],
    )
