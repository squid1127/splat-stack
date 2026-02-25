"""Configuration loader for Splat Stack."""

from .root import RootConfig
from .validation import format_validation_error
from pathlib import Path
import yaml

from pydantic import ValidationError
from typer import echo, secho

def _read_yaml(file_path: Path) -> dict:
    """Read a YAML file and return its contents as a dictionary."""
    with file_path.open("r") as f:
        return yaml.safe_load(f)

def _read_dir(dir_path: Path, create: bool = True) -> dict[str, dict]:
    """Read all YAML files in a directory and return a dictionary of their contents. If check is True, raise an error if the directory does not exist or is not a directory."""
    if create and not dir_path.is_dir():
        if dir_path.exists():
            raise ValueError(f"Expected {dir_path} to be a directory, but it is not.")
        else:
            echo(f"[Config] Directory {dir_path} does not exist. Creating it...")
            dir_path.mkdir(parents=True, exist_ok=True)
    data = {}
    for yaml_file in dir_path.glob("*.yaml"):
        key = yaml_file.stem
        data[key] = _read_yaml(yaml_file)
    return data

def load_config(config_dir: Path) -> RootConfig:
    """Load the root configuration from a YAML file."""
    
    echo(f"[Config] Loading root configuration from {config_dir}...")
    
    if not config_dir.is_dir():
        raise ValueError(f"Config directory -> {config_dir} does not exist or is not a directory.")
    
    networks = _read_dir(config_dir / "networks", create=True)
    capabilities = _read_dir(config_dir / "capabilities", create=True)

    try:
        return RootConfig(networks=networks, capabilities=capabilities)
    except ValidationError as e:
        error_msg = format_validation_error(e, config_source="Config Directory", model=RootConfig)
        secho(error_msg, fg="red", err=True)
        raise SystemExit(1) from e