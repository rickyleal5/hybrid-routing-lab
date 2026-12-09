# Hybrid Routing Lab - OSPF and Redundancy

**Project 01**

A hybrid routing lab integrating physical Cisco hardware, virtual Cisco routers, and Linux endpoints using OSPFv2.

The project demonstrates dynamic routing, equal-cost multipath (ECMP), routing redundancy, failure recovery, management isolation, and Python-based network automation.

This homelab and its associated projects are intended solely for evaluation, demonstration, and Cisco IOS education in a non-production environment.

## Network Topology

![Logical topology](diagrams/logical-topology.svg)

[Physical topology](diagrams/physical-topology.svg)

## Technologies

| Component | Technology |
|---|---|
| Physical routing | Cisco ISR4331, TP-Link ER605 |
| Virtual routing | Cisco CML, IOSv |
| Virtualization | VMware Workstation |
| Management | Ubuntu Server, SSH |
| Physical endpoint | Raspberry Pi 3B |
| Virtual endpoint | Alpine Linux |
| Automation | Python, Netmiko |
| Routing protocol | OSPFv2 |

## Implementation

- Integrated physical and virtual routers through dedicated Ethernet bridges.
- Established six OSPF adjacencies across five routers in Area 0.
- Implemented redundant routing paths using equal-cost multipath.
- Configured passive interfaces, point-to-point OSPF network types, and consistent transit-link costs.
- Isolated ISR4331 management traffic using a dedicated management VRF.
- Established bidirectional connectivity between physical and virtual Linux clients.
- Developed Python utilities for configuration backups, management verification, and operational data collection.

## Network Validation and Results

The network was validated under normal operating conditions and controlled failure scenarios.

| Scenario | Observed behavior |
|---|---|
| Normal operation | OSPF adjacencies established, ECMP installed, and end-to-end connectivity verified. |
| Individual physical transit-link failures | Traffic recovered automatically through the remaining routing path. |
| Internal virtual link failure | OSPF recalculated available paths without losing local ISR4331 adjacencies. |
| Complete physical-to-virtual disconnection | Virtual network reachability was lost as expected, while ISR4331 management and physical client routing remained available. |
| Link restoration | OSPF adjacencies, redundant paths, and endpoint connectivity recovered without manual routing corrections. |
| Independent CML deployment | Virtual topology import, initialization, restart, and hybrid integration were successfully validated. |

Final connectivity testing confirmed bidirectional communication between the Raspberry Pi and Alpine Linux endpoints without packet loss.

Operational validation included OSPF neighbor inspection, link-state database analysis, routing-table verification, forwarding-path inspection, and continuous ICMP monitoring during failure and recovery scenarios.

Detailed test results, observed recovery intervals, and validation limitations are available in the [network validation document](docs/validation.md).

## Network Automation

Python utilities were developed to support repeatable network management and troubleshooting through SSH.

| Utility | Purpose |
|---|---|
| [backup_config.py](automation/backup/backup_config.py) | Retrieve and securely store device configurations |
| [verify_baseline.py](automation/verification/verify_baseline.py) | Verify the router's management baseline |
| [collect_ospf.py](automation/verification/collect_ospf.py) | Collect OSPF and routing operational data |
| [ospf.yaml](automation/verification/ospf.yaml) | Define the expected OSPF operational state |

The utilities use Netmiko, a shared SSH connection module, and read-only network device commands.

Management checks are automated, while collected OSPF operational data is manually evaluated against the expected network state.

## Project Resources

| Resource | Description |
|---|---|
| [Architecture](docs/architecture.md) | Network design and IP addressing |
| [Deployment](docs/deployment.md) | Lab reproduction instructions |
| [Validation](docs/validation.md) | Failure scenarios, measurements, and results |
| [Configurations](configs/) | Sanitized device configurations |
| [CML topology](cml/) | Importable virtual lab template |
| [Operational evidence](evidence/baseline.txt) | Timestamped OSPF operational data |

## Scope and Limitations

This isolated educational lab demonstrates routing-path redundancy rather than production-grade high availability. The virtual routers share a single physical host, and endpoint connections remain single-homed.

The lab uses legacy software and disposable educational credentials.