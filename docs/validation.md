# Network Validation

## Routing and Redundancy

The hybrid network was validated under normal operating conditions and controlled failure scenarios.

| Scenario | Observed result |
|---|---|
| Normal operation | OSPF adjacencies established, ECMP installed, and endpoint connectivity verified. |
| Individual physical link failures | Traffic recovered through the remaining routing path. |
| Internal virtual link failure | OSPF recalculated available paths while local ISR4331 adjacencies remained established. |
| Complete transit disconnection | Virtual network reachability was lost while ISR4331 management and physical client routing remained available. |
| Link restoration | Routing redundancy and endpoint connectivity recovered automatically. |

All scenarios behaved as expected without requiring manual routing corrections.

## Failure and Recovery Measurements

Continuous ICMP probes were transmitted at 200 ms intervals between the physical and virtual clients.

| Failure scenario | Observed reply gap |
|---|---:|
| Physical Link 2 | 3.670 s |
| Physical Link 1 | 11.825 s |
| Internal virtual link | 5.912 s |

These measurements represent observed connectivity interruptions rather than exact OSPF convergence times.

## Deployment Verification

The operational CML topology was independently imported, initialized, restarted, and integrated with the physical routing infrastructure.

OSPF operation, configuration persistence, and endpoint connectivity were successfully verified.

The public topology was subsequently sanitized and renamed. The final public template was not independently retested.

## Final Operational State

The ISR4331 operational state was collected using Python and Netmiko on December 8, 2026.

| Parameter | Observed state |
|---|---|
| OSPF neighbors | Three FULL adjacencies |
| OSPF database | Five Type 1 Router LSAs |
| Transit interface costs | 1 |
| Physical client network | OSPF metric 101 |
| Virtual client network | OSPF metric 3 |
| ECMP | Two equal-cost next hops |
| Global default route | None |

The collected data matched the [expected OSPF state](../automation/verification/ospf.yaml).

## End-to-End Connectivity

| Direction | Packet loss | Average RTT |
|---|---:|---:|
| Raspberry Pi -> Alpine | 0% | 10.452 ms |
| Alpine -> Raspberry Pi | 0% | 8.074 ms |

Five ICMP probes were transmitted in each direction, confirming successful bidirectional connectivity.

## Operational Evidence

[Final OSPF baseline capture](../evidence/baseline.txt)

The evidence contains timestamped CLI output collected directly from the physical ISR4331.

These results demonstrate routing redundancy and automatic recovery in a controlled educational environment, not production-grade availability or performance guarantees.