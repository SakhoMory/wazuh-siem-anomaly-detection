# Evaluation of Rule-Based and Behavioral Anomaly Detection Using Wazuh SIEM and Python
## Authors

- Mory Sakho
- Rachel Batista Gil
- Devharsh Trivedi

**Affiliation:** LaGuardia Community College, City University of New York (CUNY)
This project evaluates Python-based CPU behavioral anomaly detection and Wazuh rule-based authentication monitoring in a controlled virtual laboratory.
## Repository Structure

- `Data/` — CSV datasets, experimental measurements, and evaluation results.
- `Paper/` — Final research paper, LaTeX source files, figures, and supporting images.
- `Scripts/` — Python scripts for anomaly detection, baseline collection, workload generation, and experimental evaluation.
## Laboratory environment

Windows 11, Hyper-V, Ubuntu Server 24.04, Kali Linux, Wazuh 4.14.10 and Python 3.14.8. The host used an AMD Ryzen 7 5000 series processor and 16 GB RAM.

Create an internal Hyper-V switch named `real_wazuh`. Connect each VM to this switch and to the Default Switch for internet access. The internal network uses the following addresses:

| Device | Address |
|---|---|
| Windows host | 192.168.100.1/24 |
| Ubuntu server | 192.168.100.10/24 |
| Kali endpoint | 192.168.100.20/24 |

## Ubuntu network configuration

The following commands and settings are preserved from the paper. Verify interface names before applying them on another system.

```bash
sudo nano /etc/netplan/50-cloud-init.yaml
```

```yaml
network:
  version: 2
  ethernets:
    eth0:
      dhcp4: false
      addresses:
        - 192.168.100.10/24
    eth1:
      dhcp4: true
```

```bash
sudo netplan generate
sudo netplan try
ip -br addr
```

## Kali network configuration

```bash
nmcli device status
sudo nmcli connection add type ethernet \
ifname eth0 con-name wazuh-lab \
ipv4.method manual \
ipv4.addresses 192.168.100.20/24 \
ipv6.method disabled
sudo nmcli connection up wazuh-lab
ip -br addr
```

Verify connectivity between the VMs using ping.

## Wazuh server installation

Obtain the version-appropriate installation assistant from the official [Wazuh documentation](https://documentation.wazuh.com/). The paper records the following all-in-one installation command, run on Ubuntu:

```bash
sudo bash wazuh-install.sh -a
```

Verify the manager, indexer, dashboard and Filebeat services:

```bash
sudo systemctl is-active wazuh-manager wazuh-indexer wazuh-dashboard filebeat
```

All four services should be active. Access the dashboard from the Windows host using the server's static address.

## Wazuh agent configuration and verification

Install the Kali agent using the official Wazuh installation instructions. The paper does not record the original package installation command. Configure the manager address as `192.168.100.10` in `/var/ossec/etc/ossec.conf`.

```bash
sudo grep '<address>' /var/ossec/etc/ossec.conf
sudo systemctl restart wazuh-agent
sudo systemctl is-active wazuh-agent
```

Confirm that the dashboard shows `kali-agent` as active at `192.168.100.20`.

## Python environment

```bash
python3 --version
python3 -c "import psutil; print(psutil.__version__)"
```

The experiments use psutil for CPU monitoring and Python statistical and CSV processing libraries.
## Reproducing the Extended CPU Experiments

The extended CPU baseline contains 2,677 original observations, divided chronologically into 1,338 calibration samples and 1,339 evaluation samples.

To reproduce the baseline threshold analysis, run the following command from the repository's root directory:

`python Scripts/cpu_threshold_analysis.py`

To reproduce the nine additional CPU workload trials, run:

`python Scripts/cpu_extended_workload_analysis.py`

Both scripts use the original experimental measurements stored in the `Data/` directory and require only Python's standard library.

The analysis scripts were successfully tested on Ubuntu and Windows, producing identical results for the evaluated detection methods.

## Responsible use

Use these procedures only in authorized laboratory environments. Review all scripts, datasets, screenshots and configuration files before publication. Do not publish passwords, tokens, private keys or confidential records. Alerts require contextual human review.

## Supplementary Experiments

This repository also contains supplementary CPU workload experiments, including shared monitoring and smaller workload trials. These files are provided for transparency and future research. Their results are not included in the final research paper's reported findings.
