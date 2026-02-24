"""Typer app"""

import typer

app = typer.Typer(
    name="splat-stack",
    help="A tool for creating declarative Velocity network stacks with docker.",
    add_completion=False,
)

@app.command()
def main():
    """Main entry point for the application."""
    typer.echo("Welcome to Splat Stack! This is the main entry point.")