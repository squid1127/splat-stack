"""Capabilities configuration for Splat Stack"""

from pydantic import BaseModel, Field, field_validator
from pathlib import Path

from .enums import PluginSource, ProxyType, BackendServerType

class PluginConfig(BaseModel):
    """Configuration for a single plugin."""
    name: str = Field(..., description="The local name of the plugin.")
    source: PluginSource = Field(..., description="The source of the plugin.")
    source_id: str = Field(..., description="The identifier for the plugin source (e.g., file path for local, project ID for modrinth).")
    source_version: str | None = Field(None, description="The version id of the plugin to use (optional, may be required for some sources).")
    
    @field_validator("source_id")
    @classmethod
    def validate_source_id(cls, value, info):
        """Validate the source_id based on the source."""
        # In Pydantic v2, info.data contains the field values
        source = info.data.get("source")
        if source == PluginSource.LOCAL:
            # For local plugins, the source_id should be a valid file path (basic check)
            if not value or not isinstance(value, str) or not (Path(value).exists() and Path(value).is_file()):
                raise ValueError("For local plugins, source_id must be a valid file path.")
        elif source in {PluginSource.MODRINTH, PluginSource.HANGAR}:
            # For modrinth and hangar, the source_id should be a non-empty string (project ID)
            if not value or not isinstance(value, str):
                raise ValueError(f"For {source} plugins, source_id must be a non-empty string representing the project ID.")
        return value
    
class CapabilityConfig(BaseModel):
    """Configuration for a single capability."""
    name: str = Field(..., description="The name of the capability.")
    description: str = Field(..., description="A brief description of the capability.")
    
    server_types: list[ProxyType | BackendServerType] = Field(..., description="A list of server types that this capability is compatible with.")
    plugins: list[PluginConfig] = Field(..., description="A list of plugins associated with this capability.")
    templates: list[str] = Field(..., description="A list of template names associated with this capability.")