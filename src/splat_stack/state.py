"""Global state for splat-stack CLI"""

from typing import Optional
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class State:
    debug: bool = False
    config_dir: Optional[Path] = None
    network: Optional[str] = None
    
    def __post_init__(self):
        if self.config_dir is not None:
            if not isinstance(self.config_dir, Path):
                raise ValueError(f"config_dir must be a Path object, got {type(self.config_dir)}")
            if not self.config_dir.exists() or not self.config_dir.is_dir():
                raise ValueError(f"Config directory {self.config_dir} does not exist or is not a directory")