"""Typer app"""

import typer

app = typer.Typer(
    name="splat-stack",
    help="A tool for creating declarative Velocity network stacks with docker.",
    add_completion=False,
)