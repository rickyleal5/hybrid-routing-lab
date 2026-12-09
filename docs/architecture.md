# Network Architecture

## Infrastructure

![Physical topology](../diagrams/physical-topology.svg)

| Component | Platform | Role |
|---|---|---|
| R1-ISR4331 | Cisco ISR4331/K9 | Physical core router |
| ER605 | TP-Link ER605 V2 | Physical client gateway |
| R1-CML, R2-CML | Cisco IOSv | Virtual transit routers |
| R3-CML | Cisco IOSv | Virtual client gateway |
| lab-client-01 | Raspberry Pi 3B / Debian | Physical endpoint |
| vclient-01 | Alpine Linux | Virtual endpoint |
| net-mgmt-01 | Ubuntu Server VM | Management and automation |

CML 2.10.1 Personal runs on a Dell OptiPlex 3060 SFF
with an Intel i5-8600, 32 GB RAM and Intel I350-T4 NIC.
The CML VM uses 20 GB RAM, 4 vCPUs and a 100 GB disk.
The Ubuntu management VM runs separately on a Dell G3.

## Physical-to-Virtual Integration

| Physical adapter | VMware network | CML interface | CML bridge |
|---|---|---|---|
| LAB-PORT1 | VMnet2 | ens32 | bridge1 |
| LAB-PORT2 | VMnet3 | ens33 | bridge2 |

Each transit link uses a separate Layer 2 segment.
The Windows data adapters are dedicated to VMware bridging.

## Transit Addressing

| Network | Endpoint A | Endpoint B |
|---|---|---|
| 10.100.0.0/30 | ISR Gi0/0/0 (.1) | R1 Gi0/0 (.2) |
| 10.100.0.4/30 | ISR Gi0/0/1 (.5) | R2 Gi0/0 (.6) |
| 10.100.0.8/30 | R1 Gi0/1 (.9) | R2 Gi0/1 (.10) |
| 10.100.0.12/30 | R1 Gi0/2 (.13) | R3 Gi0/1 (.14) |
| 10.100.0.16/30 | R2 Gi0/2 (.17) | R3 Gi0/2 (.18) |
| 10.20.20.0/30 | ISR Gi0/0/2 (.1) | ER605 VLAN 20 (.2) |

## Router IDs

| Router | OSPF router ID |
|---|---|
| R1-ISR4331 | 10.255.1.1 |
| R1-CML | 10.255.1.2 |
| R2-CML | 10.255.1.3 |
| R3-CML | 10.255.1.4 |
| ER605 | 10.255.1.5 |

Cisco router IDs correspond to Loopback0 /32 addresses.
The ER605 router ID is manually assigned without a loopback.

## Client and Management Networks

| Network | Device | Address |
|---|---|---|
| 192.168.30.0/24 | Raspberry Pi | 192.168.30.102 |
| 192.168.30.0/24 | ER605 VLAN 30 | 192.168.30.1 |
| 192.168.50.0/24 | Alpine | 192.168.50.10 |
| 192.168.50.0/24 | R3-CML Gi0/0 | 192.168.50.1 |
| 10.10.10.0/24 | ISR4331 Gi0 | 10.10.10.1 |
| 10.10.10.0/24 | Ubuntu ens37 | 10.10.10.10 |

The Pi uses persistent static routes without a default route.
Alpine uses R3-CML as its default gateway.
ISR4331 management uses the Mgmt-intf VRF, excluded from OSPF.
The Raspberry Pi uses temporary in-band management through VLAN 30. The management laptop connects to ER605 Port 4, while the Pi connects to Port 3. Both ports belong to the same client VLAN.

A dedicated Raspberry Pi management interface is deferred to Project 02.

See the [Raspberry Pi configuration](../configs/lab-client-01.md) and [ER605 configuration](../configs/ER605.md) for details.

## OSPF Design

- Single Area 0 with five routers and six FULL adjacencies.
- Cisco process 1, reference bandwidth 1000 Mbps, maximum-paths 2.
- Point-to-point transit interfaces, cost 1, hello/dead timers 10/40.
- Passive loopback and client-facing interfaces.

### Expected ISR4331 Routes

| Destination | AD / Metric | Next hops |
|---|---|---|
| 192.168.30.0/24 | 110 / 101 | 10.20.20.2 |
| 192.168.50.0/24 | 110 / 3 | 10.100.0.2, 10.100.0.6 |

Both virtual client paths have a total cost of 3 (1 + 1 + 1).
The physical client path has a cost of 101 (1 + 100).

## Failure Domains

Individual transit-link failures can be bypassed through
alternative OSPF paths. ISR4331 management access remains independent
of the routed data-plane topology.

Both physical transit links share the ISR4331, Intel I350-T4
and virtualization host. Physical carrier loss may not propagate
to IOSv interfaces through VMware and CML.

The architecture provides path redundancy, not hardware HA.

See [device configurations](../configs/) for implementation
details and [validation](validation.md) for measured results.
