---
title: Data Center Interconnect Reference Guide Labs
author: Berkin Kartal
date: 24/05/2023
version: 1.2
---

# Table of Contents
- [Topology Diagram](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#topology-diagram)
- [Related reading material](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#related-reading-material)
- [Features and Services](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/dci_labs#features-and-services)
- [AIR lab](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#air-lab)
- [Ansible playbooks in repo](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#ansible-playbooks-in-repo)
- [Scripting functions](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#scripting-functions)
- [How to restore from a saved lab config ](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#how-to-restore-from-a-saved-lab-config)
- [How to save / backup config from existing lab to oob-mgmt-server](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#how-to-save--backup-config-from-existing-lab-to-oob-mgmt-server)
- [How to clean up all switch configs in AIR](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#how-to-clean-up-all-switch-configs-in-air)
- [How to run end to end tests](https://github.com/berkinkartal/cumulus_ansible_modules/blob/main/README.md#how-to-run-end-to-end-tests)


This document aims at helping the user to be able to connect and use AIR labs created for DCI Reference Guide document

In general labs cover three main use cases:

- Layer-2 Fabric Extension using EVPN/VXLAN signaling
- Layer-3 routed VRF extension over EVPN/VXLAN fabric with Type-5 prefixes
- Layer-3 routed VRF extension over EVPN/VXLAN fabric with Type-5 prefixes and leaking VRF routes

## Topology Diagram
![DCI Topology diagram](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/dci_labs/topology/DCI_Scenario-I.svg)

## Related reading material


Before doing any further reading on this lab guide, please make sure that you read and digest the following reference guide which is the foundation of all this lab.
DCI reference guide :   [Data Center Interconnect Reference Design Guide](https://docs.nvidia.com/networking-ethernet-software/guides/Data-Center-Interconnect-Reference-Design-Guide/) 

## Features and Services

This repo includes configuration of the following features and services:
 * [EVPN-MH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/) L2 server redundancy 
 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundacy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [Distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing)

## AIR lab

- [NVDIA AIR Lab with generic DCI topology](https://air.nvidia.com/marketplace?demo_id=77b72253-0a82-4148-b34d-a07dbef8f242)
- Connectivity via AIR web GUI or SSH console (needs to be enabled from `ENABLE SSH` button under console window on AIR GUI)
- oob-mgmt-server access credentials : `ubuntu`/`nvidia`
- All switches can be connected from oob-management-server using SSH public key authentication (example : `ssh cumulus@leaf01`)
- Linux servers' access credentials : `ubuntu`/`nvidia`
- User is required to change password on oob-mgmt-server after logging in

## Cloning the repo
```
ubuntu@oob-mgmt-server:~$ git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/
ubuntu@oob-mgmt-server:~$ git checkout dci_labs
```

## Ansible playbooks in repo

Repository "cumulus_ansible_modules" is cloned to the home folder (/home/ubuntu/) of oob-mgmt-server VM and consists of the following scripts & playbooks:

- In order to run the scripting, the user should be in /home/ubuntu/cumulus_ansible_modules folder, which is the root for the repo
```
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$
```
- "lab_setup.sh" : a bash script in the repository which calls necessary ansible playbooks with required arguments in order to save/backup and restore existing configurations
- all configs are stored in the repo directory structure, so it's easy to revert back to previously prepared config or save your existing config
- There's a cleanup function implemented in the script which wipes everything but the hostname of the switch
- This environment covers three separate labs intended for three different use cases. 
  - DCI Layer2 stretch topology
  - Layer3 VRF stretch topology
  - Layer3 VRF stretch topology with route leaking

Topology related information, diagram in svg and in png format, topology dot file and json file are located in 'topology/' folder
| File Name                    | Description                        |
| ---------------------------- | ---------------------------------- |
| topology/DCI_Scenario-I.dot  | AIR topology file                  |
| topology/DCI_Scenario-I.json | AIR json file                      |
| topology/DCI_Scenario-I.svg  | AIR generated topology diagram     |
| topology/DCI_Scenario-I.png  | png format topology diagram        |
| topology/dci1.png            | Simple hand drawn topology         |



Saved reference configuration is under 'backups/' folder
| File Name                         | Description                        |
| --------------------------------- | ---------------------------------- |
| backups/evpn_l2_dci_backups       | Layer2 stretch topology configs    |
| backups/evpn_l3_dci_backups       | Layer3 VRF stretch topology configs    |
| backups/evpn_l3_dci_route-leaking | Layer3 VRF stretch topology with route leaking configs    |


Users can save their own  configuration is under 'backups2/' folder when a custom change needs to be made or a previously prepared custom config must be loaded which is different than reference configuration
| File Name                         | Description                        |
| --------------------------------- | ---------------------------------- |
| backups2/evpn_l2_dci_backups       | Layer2 stretch topology configs    |
| backups2/evpn_l3_dci_backups       | Layer3 VRF stretch topology configs    |
| backups2/evpn_l3_dci_route-leaking | Layer3 VRF stretch topology with route leaking configs    |


## DCI Lab scenarios
Each section below will explain how to run each individual lab and how to diagnose
  ### DCI Layer2 stretch topology
  In order to run this lab, you must run the following script with given arguments:
  ```
  ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 1 -R
  ```
  ### Layer3 VRF stretch topology
  In order to run this lab, you must run the following script with given arguments:
  ```
  ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 2 -R
  ```
  ### Layer3 VRF stretch topology with route leaking
  In order to run this lab, you must run the following script with given arguments:
  ```
  ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 2 -R
  ```

## Scripting functions
All the configuration backup and restore operations in this lab is scripted and there's a quick healthcheck function added into the main 'lab_setup.sh' bash script.
Here's the list of functions implemented in this script:
| Function                         | Description                                                                                                         | Command line argument |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------- | --------------------- |
| Restore from Reference Config    | Load configuration based on a selected use case (1\|2\|3) from Reference configs, must be used with '-t' argument   | -R                    |
| Restore from customized Config   | Load configuration based on a selected use case (1\|2\|3) from customized configs, must be used with '-t' argument  | -r                    |
| Backup as customized Config      | Backup customized configuration for a selected use case (1\|2\|3), must be used with '-t' argument                  | -b                    |
| Select use case                  | Select a use case for Backup/Restore/Test operations                                                                | -t [1\|2\|3]          |
| Clean up all configs             | Clean up all configs with a minimum default configuration                                                           | -C                    |
| Run end to end connectivity tests| Run ping tests from server to server based on a selected use case (1\|2\|3), must be used with '-t' argument        | -p                    |

## How to restore from a saved lab config 

The script 'lab_setup.sh' should be provided with command line arguments what will select corresponding use case and desired restore action (either from custom saved config or from predefined reference config)

These are the use cases covered in this lab:

| Use Case ID | Use Case Name              | Description                                                |
| ------------| -------------------------- | ---------------------------------------------------------- |
| 1           | evpn_l2_dci_backups        | Layer2 stretch topology use case                           |
| 2           | evpn_l3_dci_backups        | Layer3 VRF stretch topology use case                       |
| 3           | evpn_l3_dci_route-leaking  | Layer3 VRF stretch topology with route leaking use case   |

Based on the use case, user must select the corresponding "Use case ID" (1 | 2 | 3) in order to restore the right config on simulated environment.

Additonally the correct restore action must be selected as a command line argument:
| Argument  | Description                                   |
| --------- | --------------------------------------------- |
| -r        | restore custom config from Backups2 folder    |
| -R        | Restore reference config from Backups folder  |

### Examples

Following example restores switch and server configs `Layer2 stretch topology use case` from reference config

```
./lab_setup.sh -t 1 -R
```

Following example restores switch and server configs `Layer3 VRF stretch topology use case` from reference config

```
./lab_setup.sh -t 2 -R
```

Following example restores switch and server configs `Layer3 VRF stretch topology with route leaking use case` from custom config store (under backups2 folder)

```
./lab_setup.sh -t 3 -r
```

## How to save / backup config from existing lab to oob-mgmt-server


If you'd like to save your custom config changes to oob-mgmt-server and pull the config for later use:
| Argument  | Description                                           |
| --------- | ----------------------------------------------------- |
| -b        | Backup custom config from AIR lab to Backups2 folder  |


### Examples

Following example backs up switch and server configs for `Layer2 stretch topology use case` into repo

```
./lab_setup.sh -t 1 -b
```

Following example backs up switch and server configs for `Layer3 VRF stretch topology use case` into repo

```
./lab_setup.sh -t 2 -R
```


## How to clean up all switch configs in AIR


If you'd like to start the lab from scratch and configure everything yourself, it's possible to wipe out all switch configs from the script:use:
| Argument  | Description                                           |
| --------- | ----------------------------------------------------- |
| -C        | Clean up all switch configs from AIR lab              |


### Example

```
./lab_setup.sh -C
```
## How to run end to end tests

If you'd like to run a simple end to end ping test between servers attached to the fabric, there're four servers attached to the topology (please see the diagram for server01, server02, server03 and server04). Based on the selected use case (1|2|3) topology these servers have particular connecitivity in between each other. For example in use case #1 (L2 stretch), server01 and server03 are in the same broadcast domand and in the same IP subnet. Therefore they're L2 adjacent to each other and should see each others' MAC in their ARP cache, same for server02 and server04. However they cannot communicate cross VRF (server01 <==> server02 or server01 <==> server04>). Details of each use cases' connetivity options are explained in the DCI reference guide (linked top of this file).


### Examples

Following example runs pre-defined test commands for use case #1
```
./lab_setup.sh -t 1 -p
```

Following example runs pre-defined test commands for use case #1
```
./lab_setup.sh -t 2 -p
```

Following example runs pre-defined test commands for use case #3 and shows the full output:
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 3 -p
Running tests for evpn_l3_dci_route-leaking
server01 | CHANGED | rc=0 >>
PING 192.168.10.110 (192.168.10.110) from 192.168.1.10 : 56(84) bytes of data.
64 bytes from 192.168.10.110: icmp_seq=1 ttl=61 time=3.31 ms
64 bytes from 192.168.10.110: icmp_seq=2 ttl=61 time=2.90 ms
64 bytes from 192.168.10.110: icmp_seq=3 ttl=61 time=3.29 ms
64 bytes from 192.168.10.110: icmp_seq=4 ttl=61 time=3.41 ms

--- 192.168.10.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
rtt min/avg/max/mdev = 2.901/3.229/3.414/0.203 ms
leaf01 | CHANGED | rc=0 >>
show ip route vrf RED
======================
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP,
       F - PBR, f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 02:52:43
C * 192.168.1.0/24 [0/1024] is directly connected, vlan10-v0, 02:52:43
C>* 192.168.1.0/24 is directly connected, vlan10, 02:52:43
B>* 192.168.2.0/24 [20/0] via 10.10.10.10, vlan220_l3 onlink, weight 1, 02:33:13
  *                       via 10.10.10.11, vlan220_l3 onlink, weight 1, 02:33:13
B>* 192.168.10.0/24 [20/0] via 10.10.20.10, vxlan99 (vrf default) onlink, label 5002, weight 1, 02:33:13
  *                        via 10.10.20.11, vxlan99 (vrf default) onlink, label 5002, weight 1, 02:33:13
B>* 192.168.20.0/24 [20/0] via 10.10.20.10, vxlan99 (vrf default) onlink, label 5001, weight 1, 02:27:53
  *                        via 10.10.20.11, vxlan99 (vrf default) onlink, label 5001, weight 1, 02:27:53



show ipv6 route vrf RED
========================
Codes: K - kernel route, C - connected, S - static, R - RIPng,
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table,
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR,
       f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 02:52:43
C * fe80::/64 is directly connected, vlan220_l3, 02:52:43
C * fe80::/64 is directly connected, vlan10-v0, 02:52:43
C>* fe80::/64 is directly connected, vlan10, 02:52:43
server02 | CHANGED | rc=0 >>
PING 192.168.20.110 (192.168.20.110) from 192.168.2.10 : 56(84) bytes of data.
64 bytes from 192.168.20.110: icmp_seq=1 ttl=61 time=3.32 ms
64 bytes from 192.168.20.110: icmp_seq=2 ttl=61 time=2.60 ms
64 bytes from 192.168.20.110: icmp_seq=3 ttl=61 time=3.33 ms
64 bytes from 192.168.20.110: icmp_seq=4 ttl=61 time=3.08 ms

--- 192.168.20.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3005ms
rtt min/avg/max/mdev = 2.607/3.087/3.338/0.294 ms
server01 | CHANGED | rc=0 >>
PING 192.168.2.10 (192.168.2.10) from 192.168.1.10 : 56(84) bytes of data.
64 bytes from 192.168.2.10: icmp_seq=1 ttl=61 time=2.78 ms
64 bytes from 192.168.2.10: icmp_seq=2 ttl=61 time=2.90 ms
64 bytes from 192.168.2.10: icmp_seq=3 ttl=61 time=2.68 ms
64 bytes from 192.168.2.10: icmp_seq=4 ttl=61 time=2.85 ms

--- 192.168.2.10 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3005ms
rtt min/avg/max/mdev = 2.681/2.807/2.909/0.093 ms
leaf03 | CHANGED | rc=0 >>
show ip route vrf RED
======================
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP,
       F - PBR, f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 2d04h34m
B>* 192.168.1.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4002, weight 1, 02:30:04
  *                       via 10.10.10.11, vxlan99 (vrf default) onlink, label 4002, weight 1, 02:30:04
B>* 192.168.2.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4001, weight 1, 02:30:04
  *                       via 10.10.10.11, vxlan99 (vrf default) onlink, label 4001, weight 1, 02:30:04
C * 192.168.10.0/24 [0/1024] is directly connected, vlan1010-v0, 03:27:19
C>* 192.168.10.0/24 is directly connected, vlan1010, 03:27:19
B>* 192.168.20.0/24 [20/0] via 10.10.20.10, vlan220_l3 onlink, weight 1, 02:28:04
  *                        via 10.10.20.11, vlan220_l3 onlink, weight 1, 02:28:04



show ipv6 route vrf RED
========================
Codes: K - kernel route, C - connected, S - static, R - RIPng,
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table,
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR,
       f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 2d04h34m
C * fe80::/64 is directly connected, vlan1010, 03:27:18
C * fe80::/64 is directly connected, vlan1010-v0, 03:27:19
C>* fe80::/64 is directly connected, vlan220_l3, 2d04h34m
server02 | CHANGED | rc=0 >>
PING 192.168.10.110 (192.168.10.110) from 192.168.2.10 : 56(84) bytes of data.
64 bytes from 192.168.10.110: icmp_seq=1 ttl=61 time=2.91 ms
64 bytes from 192.168.10.110: icmp_seq=2 ttl=61 time=3.09 ms
64 bytes from 192.168.10.110: icmp_seq=3 ttl=61 time=3.38 ms
64 bytes from 192.168.10.110: icmp_seq=4 ttl=61 time=3.44 ms

--- 192.168.10.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
rtt min/avg/max/mdev = 2.918/3.208/3.442/0.223 ms
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$


```
# LICENSE
[Apache 2.0 License for this project](LICENSE)