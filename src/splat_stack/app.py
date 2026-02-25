"""Typer app"""

import typer
from typing import Optional
from pathlib import Path

from .state import State
from .config import load_config, NetworkConfig

app = typer.Typer(
    name="splat-stack",
    help="A tool for creating declarative Velocity network stacks with docker.",
    add_completion=False,
)

# Global state to store global options
state = State()

@app.callback()
def main_callback(
    ctx: typer.Context,
    config_dir: Optional[str] = typer.Option(None, "--config", "-c", help="Path to configuration directory"),
    debug: bool = typer.Option(False, "--debug", help="Enable debug mode"),
    network: Optional[str] = typer.Option(None, "--network", "-n", help="The name of the network configuration to use"),
):
    """
    Global options for splat-stack.
    These options can be used with any command.
    """
    global state
    state = State(debug=debug, config_dir=Path(config_dir) if config_dir else Path.cwd(), network=network)
    
    if debug:
        typer.echo(f"[App] Debug mode enabled")
    if config_dir:
        typer.echo(f"[App] Using config directory: {config_dir}")
    if network:
        typer.echo(f"[App] Using network: {network}")

@app.command()
def apply():
    """Apply the current configuration to create the stack."""
    typer.echo("[App] Applying configuration...")
    config: NetworkConfig = load_config(state.config_dir)
    