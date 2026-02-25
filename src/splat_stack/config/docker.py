"""Docker configuration for Splat Stack"""

from typing import Any

from pydantic import BaseModel, Field, DirectoryPath
from .enums import ProxyType, BackendServerType


class DockerConfig(BaseModel):
    """Configuration for Docker deployment."""

    command: str = Field(
        ...,
        description="Docker base command / path to docker executable. Needs to support docker compose commands.",
        examples=["docker", "/usr/local/bin/docker"],
    )
    data_dir: DirectoryPath | None = Field(
        None,
        description="Path to the directory where server data will be stored on the host machine, defaults to a 'data' directory in cwd.",
        examples=["/home/user/minecraft-data", "C:\\Users\\user\\minecraft-data"],
    )
    network: str | None = Field(
        None,
        description="The name of the Docker network to use for the containers, defaults to internal stack network.",
        examples=["my-custom-network", "splat-stack-network"],
    )
    user: str | None = Field(
        None,
        description="The user to run the Docker containers as, defaults to current user.",
        examples=["1000:1000", "myuser"],
    )
    image: str | None = Field(
        "itzg/minecraft-server",
        description="The Docker image to use for the server containers, defaults to 'itzg/minecraft-server' for backend servers and 'itzg/velocity' for the proxy.",
        examples=["itzg/minecraft-server", "custom/minecraft-image:latest"],
    )
