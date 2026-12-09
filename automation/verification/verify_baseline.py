import os
import re

from network.connection import connect_to_router


def verify_baseline():
    """Verify the Cisco router's management baseline."""

    hostname = re.escape(os.environ["EXPECTED_HOSTNAME"])
    version = re.escape(os.environ["EXPECTED_IOS_VERSION"])
    interface = re.escape(os.environ["EXPECTED_MGMT_INTERFACE"])
    address = re.escape(os.environ["EXPECTED_MGMT_IP"])
    vrf = re.escape(os.environ["EXPECTED_MGMT_VRF"])
    ssh_version = re.escape(os.environ["EXPECTED_SSH_VERSION"])

    checks = {
        "Hostname": (
            "show running-config | include ^hostname",
            rf"^hostname[ \t]+{hostname}[ \t]*$",
        ),
        "IOS XE version": (
            "show version",
            rf"^Cisco IOS XE Software, Version[ \t]+{version}[ \t]*$",
        ),
        "Management IP": (
            "show ip interface brief",
            rf"^{interface}[ \t]+{address}[ \t]+",
        ),
        "Management VRF": (
            f"show running-config interface {os.environ['EXPECTED_MGMT_INTERFACE']}",
            rf"^[ \t]*vrf forwarding[ \t]+{vrf}[ \t]*$",
        ),
        "SSH version": (
            "show ip ssh",
            rf"^SSH Enabled - version[ \t]+{ssh_version}[ \t]*$",
        ),
    }

    print("\nConnecting to Cisco router...\n")

    with connect_to_router() as connection:
        passed = 0

        for name, (command, pattern) in checks.items():
            output = connection.send_command(command)

            if re.search(pattern, output, re.MULTILINE):
                print(f"[PASS] {name}")
                passed += 1
            else:
                print(f"[FAIL] {name}")
                print(f"       Command: {command}")
                print(f"       Output:\n{output}")

    print(f"\nResults: {passed}/{len(checks)} checks passed")

    return passed == len(checks)


if __name__ == "__main__":
    try:
        success = verify_baseline()
        raise SystemExit(0 if success else 1)

    except Exception as error:
        print(f"[ERROR] {error}")
        raise SystemExit(1)
