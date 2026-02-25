"""Root configuration for Splat Stack."""

from pydantic import BaseModel, Field

from .network import NetworkConfig
from .capabilities import CapabilityConfig

class RootConfig(BaseModel):
    """Root configuration for Splat Stack, containing the main network configuration and capabilities."""
    
    networks: dict[str, "NetworkConfig"] = Field(
        ..., description="A dictionary of network configurations, keyed by network name."
    )
    capabilities: dict[str, "CapabilityConfig"] = Field(
        ..., description="A dictionary of capability configurations, keyed by capability name."
    )