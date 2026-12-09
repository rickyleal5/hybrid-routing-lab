from datetime import datetime, timezone

from network.connection import connect_to_router


def collect_ospf():
    """Collect operational data for OSPF validation and troubleshooting."""

    commands = {
        "Interface status": "show ip interface brief",
        "OSPF process": "show ip ospf",
        "OSPF neighbors": "show ip ospf neighbor",
        "OSPF interface parameters": "show ip ospf interface brief",
        "Link-state database": "show ip ospf database",
        "OSPF learned routes": "show ip route ospf",
        "Physical client network": "show ip route 192.168.30.0",
        "Virtual client network and ECMP": "show ip route 192.168.50.0",
        "Global routing table": "show ip route",
    }

    with connect_to_router() as connection:
        print("Project 01 - Hybrid Routing Lab")
        print("Evidence: OSPF operational state")
        print(f"Collection time (UTC): {datetime.now(timezone.utc).isoformat(timespec='seconds')}")
        print("Source: automation/verification/collect_ospf.py")
        print("Execution: python -m verification.collect_ospf")
        print("Validation method: Manual comparison against verification/ospf.yaml")
        print(f"Device: {connection.find_prompt()}")

        for description, command in commands.items():
            print(f"\n{'=' * 60}")
            print(description)
            print(f"Command: {command}")
            print("=" * 60)
            print(connection.send_command(command))


if __name__ == "__main__":
    try:
        collect_ospf()
    except Exception as error:
        print(f"[ERROR] {error}")
        raise SystemExit(1)