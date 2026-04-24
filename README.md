# NVIDIA Cumulus Linux EVPN Demo using NVUE

This branch contains Ansible automation to configure different EVPN demo scenarios using [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) on Cumulus Linux 5.6.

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
    + [ssh](roles/ssh/README.md)
    + [backup](roles/backup/README.md)

## Server Configuration Modules

This EVPN demo repository uses the following configuration modules to configure the Ubuntu servers for traffic testing:

- [NVIDIA Cumulus Linux Roles](#NVIDIA-cumulus-linux-roles)
  * [Roles](#roles)
    + [servers](roles/servers/README.md)
    + [backup](roles/backup/README.md)
    + [motd](roles/motd/README.md)
    + [ssh](roles/ssh/README.md)

## How to Use

Included in this repository are 4 different demos each with its inventories:
* [EVPN Centralized](inventories/evpn_centralized)
* [EVPN L2Only](inventories/evpn_l2only)
* [EVPN Symmetric](inventories/evpn_symmetric)
* [EVPN Multihoming](inventories/evpn_mh)

Run the `nvue.yaml` playbook with the `ansible-playbook` command and specify the desired inventory `hosts` file using the `-i` flag:
```bash
ubuntu@server:~$ git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git
ubuntu@server:~$ cd cumulus_ansible_modules/
ubuntu@server:~/cumulus_ansible_modules$ git checkout evpn_demo_nvue_5.5
ubuntu@server:~/cumulus_ansible_modules-nvue$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts 
```

## Requirements

* NVIDIA Cumulus Linux Version

  ```bash
cumulus@leaf01:mgmt:~$ nv show system
          operational          applied
--------  -------------------  -------
hostname  leaf01               cumulus
build     Cumulus Linux 5.11.0
uptime    0:13:41
timezone  Etc/UTC
  ```
  or
  ```bash
cumulus@leaf01:mgmt:~$ net show version
NCLU_VERSION=1.0-cl5.11.0u2
DISTRIB_ID="Cumulus Linux"
DISTRIB_RELEASE=5.11.0
DISTRIB_DESCRIPTION="Cumulus Linux 5.11.0"
  ```

* Ansible Version
  ```bash
ubuntu@server:~$ ansible --version
ansible [core 2.14.3]
  config file = /etc/ansible/ansible.cfg
  configured module search path = ['/home/ubuntu/.ansible/plugins/modules', '/usr/share/ansible/plugins/modules']
  ansible python module location = /usr/lib/python3/dist-packages/ansible
  ansible collection location = /home/ubuntu/.ansible/collections:/usr/share/ansible/collections
  executable location = /usr/bin/ansible
  python version = 3.10.6 (main, Nov 14 2022, 16:10:14) [GCC 11.3.0] (/usr/bin/python3)
  jinja version = 3.0.3
  libyaml = True
  ```
* Ubuntu Version
  ```bash
  ubuntu@server:~/cumulus_ansible_modules-nvue$ cat /etc/lsb-release
DISTRIB_ID=Ubuntu
DISTRIB_RELEASE=22.04
DISTRIB_CODENAME=jammy
DISTRIB_DESCRIPTION="Ubuntu 22.04.2 LTS"
  ```
