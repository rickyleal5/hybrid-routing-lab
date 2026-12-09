import os
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler


def connect_to_router():
    """Establish an SSH connection to a Cisco router."""

    router = {
        "device_type": os.environ["CISCO_DEVICE_TYPE"],
        "host": os.environ["CISCO_HOST"],
        "username": os.environ["CISCO_USERNAME"],
        "password": os.getenv("CISCO_PASSWORD") or getpass("Cisco password: "),
        "ssh_strict": True,
        "system_host_keys": True,
        "alt_host_keys": True,
        "alt_key_file": str(Path.home() / ".ssh" / "known_hosts"),
    }

    if os.getenv("CISCO_LEGACY_SSH", "false").lower() == "true":
        router["disabled_algorithms"] = {
            "keys": ["rsa-sha2-256", "rsa-sha2-512"],
        }

    return ConnectHandler(**router)
