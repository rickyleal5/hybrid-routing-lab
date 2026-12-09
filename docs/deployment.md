# Lab Deployment

## Requirements

- Cisco CML 2.10.1 Personal with IOSv and Alpine Linux images.
- VMware Workstation for the tested virtualized deployment.
- Ubuntu Server with Python and SSH connectivity for automation.
- Cisco ISR4331 and TP-Link ER605 for hybrid deployment.
- Raspberry Pi 3B or equivalent Linux endpoint.

The tested CML VM uses 4 vCPUs, 20 GB RAM and a 100 GB disk.

## 1. Prepare the CML Topology

Create a private working copy of the supplied topology:

    mkdir -p ~/lab-deployment
    chmod 700 ~/lab-deployment
    cp cml/PROJECT-01-Hybrid-Routing-Lab.yaml ~/lab-deployment/
    chmod 600 ~/lab-deployment/*.yaml

Replace the PASSWORD and ENABLE_PASSWORD placeholders with
disposable lab credentials before importing the working copy.

Import the YAML into CML and confirm:

- Three IOSv routers.
- One Alpine Linux endpoint.
- Two external connectors.
- Six links.

Cisco software images are not included in this repository.

## 2. Validate the Virtual Network

Start the virtual nodes and confirm console access.

On the IOSv routers:

    show ip interface brief
    show ip ospf neighbor
    show ip ospf database router
    show ip route ospf

Each virtual router should establish two internal FULL adjacencies.

From Alpine:

    ip addr show eth0
    ip route
    ping -c 5 192.168.50.1
    ping -c 5 10.255.1.2
    ping -c 5 10.255.1.3
    ping -c 5 10.255.1.4

## 3. Integrate Physical Devices

Configure dedicated VMware bridges and CML external connectors
according to the [architecture](architecture.md).

Apply the relevant [device configurations](../configs/).
The ISR4331 configuration is a sanitized excerpt, not a complete
device restoration file.

Configure the ER605 transit and client VLANs, OSPF settings,
and Raspberry Pi addressing and persistent routes.

Connect both ISR4331-to-CML links and the ER605 transit link.

## 4. Prepare Network Automation

From the repository root:

```bash
cd automation
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The utilities were tested with Python 3.14.4, Netmiko 4.8.0 and Paramiko 3.5.1.

Create a private environment configuration:

```bash
cp .env.example .env
chmod 600 .env
```

Review the environment settings and adjust them for the target device if necessary.

Load the environment variables:

```bash
set -a
source .env
set +a
```

Repeat this step when starting a new shell or modifying the environment configuration.

Establish SSH connectivity to the ISR4331 management interface and verify its host key before running the utilities.

The tested ISR4331 software requires legacy SSH compatibility. The shared connection module supports this through the CISCO_LEGACY_SSH environment setting while retaining strict host-key verification.

Legacy SSH compatibility is intended only for this isolated lab.

Run the utilities from the automation directory:

```bash
python -m verification.verify_baseline
python -m verification.collect_ospf
python -m backup.backup_config
```

The utilities prompt for the Cisco password when it is not supplied through the environment.

Expected management verification result: 5/5 checks passed.

Compare the collected OSPF operational output against [ospf.yaml](../automation/verification/ospf.yaml).

To save a new operational evidence capture:

```bash
set -o pipefail
python -m verification.collect_ospf | tee ospf-capture.txt
```

Confirm successful execution and review the captured output before retaining or publishing it.

Configuration backups are stored in the configured backup directory.

## 5. Verify End-to-End Connectivity

From Raspberry Pi:

    ping -c 5 192.168.50.10

From Alpine:

    ping -c 5 192.168.30.102

Confirm three FULL neighbors on the ISR4331 and two equal-cost
next hops toward 192.168.50.0/24.

Optional failure tests are described in [validation](validation.md).

## Reproducibility Notes

The original operational topology passed independent import,
restart and hybrid connectivity tests.

The public YAML was subsequently sanitized with credential
placeholders. Its structure and configuration consistency were
verified, but the final placeholder version was not independently
retested.
