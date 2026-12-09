# Raspberry Pi - Physical Linux Client

## Platform

- Device: Raspberry Pi 3 Model B Rev 1.2
- Hostname: lab-client-01
- Operating system: Debian GNU/Linux 13.7 (trixie)
- Role: Physical endpoint for hybrid network validation
- Network configuration manager: NetworkManager

## Network configuration

| Parameter | Value |
|---|---|
| Interface | eth0 |
| IPv4 address | 192.168.30.102/24 |
| Address assignment | DHCP reservation on ER605 |
| Physical connection | ER605 Port 3 |
| VLAN | 30 |
| Routing next hop | 192.168.30.1 |
| Default route | None |

## Persistent IPv4 routes

| Destination | Next hop | Observed metric |
|---|---|---|
| 192.168.0.0/24 | 192.168.30.1 | 100 |
| 10.20.20.0/30 | 192.168.30.1 | 100 |
| 10.100.0.0/24 | 192.168.30.1 | 100 |
| 10.255.1.0/24 | 192.168.30.1 | 100 |
| 192.168.50.0/24 | 192.168.30.1 | 100 |

The connected subnet 192.168.30.0/24 is installed
automatically through the Ethernet interface.

## NetworkManager settings

- Connection profile: Wired connection 1
- ipv4.method: auto
- ipv4.addresses: unset
- ipv4.gateway: unset
- ipv4.never-default: yes
- ipv4.ignore-auto-routes: no
- ipv4.ignore-auto-dns: no
- ipv4.route-metric: -1 (automatic)

The static routes are stored persistently in the
NetworkManager connection profile.

## Configuration reproduction

The following commands reproduce the relevant IPv4
settings on an existing NetworkManager connection profile.

Adjust the connection name if necessary.

    sudo nmcli connection modify "Wired connection 1" \
        ipv4.method auto \
        ipv4.addresses "" \
        ipv4.gateway "" \
        ipv4.never-default yes \
        ipv4.ignore-auto-routes no \
        ipv4.ignore-auto-dns no \
        ipv4.route-metric -1 \
        ipv4.routes "192.168.0.0/24 192.168.30.1,10.20.20.0/30 192.168.30.1,10.100.0.0/24 192.168.30.1,10.255.1.0/24 192.168.30.1,192.168.50.0/24 192.168.30.1"

    sudo nmcli connection up "Wired connection 1"

Reactivating the connection may interrupt remote access.
The ER605 DHCP reservation must be configured separately.

These reproduction commands are derived from the verified
configuration but have not been independently tested
as a fresh provisioning procedure.

## Additional observed state

- wlan0: DOWN
- docker0: DOWN (172.17.0.1/16)
- net.ipv4.ip_forward: 1

Docker and IPv4 forwarding were not required for the
Project 01 routing tests. Their existing configuration
was retained.

The Raspberry Pi operates as an endpoint rather than
an OSPF router.

## Management access

During Project 01, the Raspberry Pi is managed through its existing Ethernet interface on VLAN 30.

The management laptop connects to ER605 Port 4 using a dedicated USB Ethernet adapter (LAB-DATA-UE300). Both Port 3 and Port 4 are untagged members of VLAN 30.

SSH management is performed directly from the laptop to 192.168.30.102.

Management access from VLAN 1 was not fully resolved during Project 01. This temporary arrangement provides in-band management without requiring changes to the validated routing topology.

A dedicated Raspberry Pi management interface is deferred to Project 02.
