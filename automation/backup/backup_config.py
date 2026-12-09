import os
import re
from datetime import datetime
from pathlib import Path

from network.connection import connect_to_router


def backup_configuration():
    """Back up the Cisco router's running configuration."""

    backup_dir = Path(os.environ["BACKUP_DIR"]).expanduser().resolve()

    backup_dir.mkdir(mode=0o700, exist_ok=True)
    backup_dir.chmod(0o700)

    print("Connecting to Cisco router...")

    with connect_to_router() as connection:
        hostname = connection.find_prompt().rstrip("#>").strip()

        if not re.fullmatch(r"[A-Za-z0-9_.-]+", hostname):
            raise ValueError("Invalid device hostname")

        config = connection.send_command(
            "show running-config",
            read_timeout=60,
        )

    if not re.search(
        rf"^hostname {re.escape(hostname)}[ \t]*$",
        config,
        re.MULTILINE,
    ):
        raise ValueError("Configuration hostname missing or incorrect")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = backup_dir / f"{hostname}_{timestamp}.cfg"

    fd = os.open(
        filename,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL,
        0o600,
    )

    with os.fdopen(fd, "w", encoding="utf-8") as backup_file:
        backup_file.write(config + "\n")

    print(f"Backup saved: {filename}")
    print(f"Size: {filename.stat().st_size} bytes")


if __name__ == "__main__":
    try:
        backup_configuration()
    except Exception as error:
        print(f"Backup failed: {error}")
        raise SystemExit(1)
