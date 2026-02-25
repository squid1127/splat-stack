"""Enums for Splat Stack configuration."""

from enum import Enum

class PluginSource(str, Enum):
    """Enum for plugin sources."""
    LOCAL = "local"
    MODRINTH = "modrinth"
    HANGAR = "hangar"

class ProxyType(str, Enum):
    """Enum for proxy types."""
    VELOCITY = "velocity"
    
class BackendServerType(str, Enum):
    """Enum for backend server types."""
    PAPER = "paper"
    PURPUR = "purpur"
    FABRIC = "fabric"