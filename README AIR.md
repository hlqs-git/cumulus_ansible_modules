# NVIDIA NetQ Flow-Analysis

This environment demostrated NetQ [Flow Analisys](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Validate-Operations/Flow-Analysis/) feature.

best-practice configurations for deploying distributed inter-VLAN routing using EVPN symmetric model. In this demo, we use the [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration to present EVPN fabric with MLAG L2 redundancy on the ToR switches.




This branch contains Ansible automation to configure different EVPN demo scenarios using NVUE on Cumulus Linux 5.0 and above.

[![Pipeline](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/badges/master/pipeline.svg)](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/pipelines?scope=branches)
[![License](https://img.shields.io/badge/License-Apache%202.0-83389B.svg)](https://opensource.org/licenses/Apache-2.0)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Slack Status](https://img.shields.io/badge/Slack-2800+-F1446F)](https://slack.cumulusnetworks.com)
[![Code of Conduct](https://img.shields.io/badge/Contributing-Code%20of%20Conduct-1EB5BD)](https://docs.cumulusnetworks.com/contributor-guide/#contributor-covenant-code-of-conduct)

<img src="https://www.ansible.com/hubfs/2016_Images/Assets/Ansible-Mark-Large-RGB-BlackOutline.png" height="150" title="Ansible" align="right" /> 
<img src="https://gitlab.com/cumulus-consulting/goldenturtle/cldemo2/-/raw/master/documentation/images/cumulus-logo.svg" height="150" title="NVIDIA" align="right" />

This repository creates the NVUE `startup.yaml` file, which is the startup-configuration file of the switch. Thus, creating several switch configuration files is not necessary anymore. 

You can still use the configuration files from the [cumulus_ansible_modules](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/master) `master` branch.<br> 
But, be aware that once you apply NVUE commands on the switch, NVUE takes over the configuration files, erases them, and applies a new configuration based on the `startup.yaml`. 

## Switch Configuration Modules

This EVPN demo repository uses the following configuration modules to configure a Cumulus Linux Switch:

- [NVIDIA Cumulus Linux Roles](#NVIDIA-cumulus-linux-roles)
  * [Roles](#roles)
    + [nvue](roles/nvue/README.md)
    + [snmp](roles/snmp/README.md)
    + [ssh](roles/ssh/README.md)
    + [tacacs_client](roles/tacacs_client/README.md)
    + [backup](roles/backup/README.md)

Note: When creating these demo environments, the main playbook uses the [tacacs_server](roles/tacacs_server/README.md) role to install TACACS+ Server on the Ansible server.

## Server Configuration Modules

This EVPN demo repository uses the following configuration modules to configure a the Ubuntu servers for traffic testing:

- [NVIDIA Cumulus Linux Roles](#NVIDIA-cumulus-linux-roles)
  * [Roles](#roles)
    + [servers](roles/servers/README.md)
    + [backup](roles/backup/README.md)
    + [motd](roles/motd/README.md)
    + [ssh](roles/ssh/README.md)

## How to Use

Included in this repository are 4 different demos each with their own inventories:
* [EVPN Centralized](inventories/evpn_centralized) - [work in progress]
* [EVPN L2Only](inventories/evpn_l2only) - [work in progress]
* [EVPN Symmetric](inventories/evpn_symmetric)
* [EVPN Multihoming](inventories/evpn_mh) - [work in progress]

Run the `nvue.yaml` playbook with the `ansible-playbook` command and specify the desired inventory `hosts` file using the `-i` flag:
```bash
ubuntu@server:~$ cd cumulus_ansible_modules-nvue/
ubuntu@server:~/cumulus_ansible_modules-nvue$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts 
```

## Requirements

* NVIDIA Cumulus Linux Version
  ```bash
  cumulus@leaf01:mgmt:~$ nv show system
            operational          applied  description
  --------  -------------------  -------  ------------------------------
  hostname  leaf01               leaf01   Static hostname for the switch
  build     Cumulus Linux 5.1.0           system build version
  uptime    1 day, 0:34:26                system uptime
  timezone  Etc/UTC              Etc/UTC  system time zone
  ```
  or
  ```bash
  cumulus@leaf01:mgmt:~$ net show version
  NCLU_VERSION=1.0-cl5.1.0u8
  DISTRIB_ID="Cumulus Linux"
  DISTRIB_RELEASE=5.1.0
  DISTRIB_DESCRIPTION="Cumulus Linux 5.1.0"
  ```

* Ansible Version
  ```bash
  ubuntu@server:~/cumulus_ansible_modules-nvue$ ansible --version
  ansible 2.9.27
    config file = /home/ubuntu/cumulus_ansible_modules-nvue/ansible.cfg
    configured module search path = [u'/home/ubuntu/.ansible/plugins/modules', u'/usr/share/ansible/plugins/modules']
    ansible python module location = /usr/lib/python2.7/dist-packages/ansible
    executable location = /usr/bin/ansible
    python version = 2.7.17 (default, Mar 18 2022, 13:21:42) [GCC 7.5.0]
  ```
* Ubuntu Version
  ```bash
  ubuntu@server:~/cumulus_ansible_modules-nvue$ cat /etc/lsb-release
  DISTRIB_ID=Ubuntu
  DISTRIB_RELEASE=18.04
  DISTRIB_CODENAME=bionic
  DISTRIB_DESCRIPTION="Ubuntu 18.04.6 LTS"
  ```
