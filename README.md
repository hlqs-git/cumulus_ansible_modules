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
- [DCI Lab scenarios](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/dci_labs?ref_type=heads#dci-lab-scenarios)
  - [DCI Layer-2 stretch topology](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/dci_labs?ref_type=heads#dci-layer-2-stretch-topology)
  - [Layer-3 VRF stretch topology](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/dci_labs?ref_type=heads#layer-3-vrf-stretch-topology)
  - [Layer-3 VRF stretch topology with route leaking](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/dci_labs?ref_type=heads#layer-3-vrf-stretch-topology-with-route-leaking)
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

### DCI Layer-2 stretch topology
  In order to run this lab, you must run the following script with given arguments:
```
  ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 1 -R
Restore reference config from backups/evpn_l2_dci_backups

PLAY [DCI] *********************************************************************

TASK [Restore Switch - startup.yaml] *******************************************
Wednesday 31 May 2023  15:23:12 +0000 (0:00:00.118)       0:00:00.118 *********
changed: [leaf02]
changed: [spine03]
changed: [spine01]
changed: [spine02]
changed: [leaf03]
changed: [leaf04]
changed: [borderleaf04]
changed: [borderleaf01]
changed: [borderleaf02]
changed: [leaf01]
changed: [borderleaf03]
changed: [spine04]

TASK [Config replace] **********************************************************
Wednesday 31 May 2023  15:23:16 +0000 (0:00:04.238)       0:00:04.356 *********
changed: [spine02]
changed: [leaf03]
changed: [borderleaf02]
changed: [borderleaf04]
changed: [spine04]
changed: [leaf01]
changed: [borderleaf03]
changed: [leaf04]
changed: [spine03]
changed: [leaf02]
changed: [borderleaf01]
changed: [spine01]

TASK [Switch - Config apply] ***************************************************
Wednesday 31 May 2023  15:23:20 +0000 (0:00:04.174)       0:00:08.531 *********
changed: [spine01]
changed: [spine02]
changed: [spine03]
changed: [spine04]
changed: [borderleaf03]
changed: [borderleaf04]
changed: [leaf01]
changed: [leaf02]
changed: [leaf03]
changed: [borderleaf02]
changed: [borderleaf01]
changed: [leaf04]

PLAY [server] ******************************************************************

TASK [Restore Server - config.yaml] ********************************************
Wednesday 31 May 2023  15:23:34 +0000 (0:00:14.278)       0:00:22.809 *********
changed: [server04]
ok: [server01]
ok: [server02]
changed: [server03]

TASK [Server - Config apply] ***************************************************
Wednesday 31 May 2023  15:23:38 +0000 (0:00:03.161)       0:00:25.971 *********
changed: [server03]
changed: [server02]
changed: [server01]
changed: [server04]

PLAY RECAP *********************************************************************
borderleaf01               : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
borderleaf02               : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
borderleaf03               : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
borderleaf04               : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
leaf01                     : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
leaf02                     : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
leaf03                     : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
leaf04                     : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
server01                   : ok=2    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
server02                   : ok=2    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
server03                   : ok=2    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
server04                   : ok=2    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
spine01                    : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
spine02                    : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
spine03                    : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
spine04                    : ok=3    changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

Wednesday 31 May 2023  15:23:41 +0000 (0:00:03.808)       0:00:29.779 *********
===============================================================================
Switch - Config apply -------------------------------------------------- 14.28s
Restore Switch - startup.yaml ------------------------------------------- 4.24s
Config replace ---------------------------------------------------------- 4.17s
Server - Config apply --------------------------------------------------- 3.81s
Restore Server - config.yaml -------------------------------------------- 3.16s
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$
```
on leaf01:
```
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn es 
ES Flags: B - bypass, L local, R remote, I inconsistent 
VTEP Flags: E ESR/Type-4, A active nexthop 
ESI                            Flags RD                    #VNIs    VTEPs 
03:00:00:00:00:00:aa:00:00:01  LR    10.10.10.1:3          1        10.10.10.2(EA) 
03:00:00:00:00:00:aa:00:00:02  LR    10.10.10.1:4          1        10.10.10.2(EA) 
03:00:00:00:00:00:bb:00:00:01  R     -                     1        10.10.20.1(A),10.10.20.2(A) 
03:00:00:00:00:00:bb:00:00:02  R     -                     1        10.10.20.1(A),10.10.20.2(A) 
cumulus@leaf01:mgmt:~$  net show bgp evpn vni 
Advertise Gateway Macip: Disabled 
Advertise SVI Macip: Disabled 
Advertise All VNI flag: Enabled 
BUM flooding: Head-end replication 
VXLAN flooding: Enabled 
Number of L2 VNIs: 2 
Number of L3 VNIs: 2 
Flags: * - Kernel 
  VNI        Type RD                    Import RT                 Export RT                 Tenant VRF 
* 20         L2   10.10.10.1:2          65101:20                  65101:20                 GREEN 
* 10         L2   10.10.10.1:7          65101:10                  65101:10                 RED 
* 4002       L3   10.10.10.1:5          65101:4002                65101:4002               GREEN 
* 4001       L3   10.10.10.1:6          65101:4001                65101:4001               RED 
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table 
    age    bridge-domain  entry-type  interface   last-update  MAC address        src-vni  vlan  vni   Summary 
--  -----  -------------  ----------  ----------  -----------  -----------------  -------  ----  ----  ---------------------- 
0   5      br_default     static      bond2       984          48:b0:2d:9d:31:ae           20 
1   186    br_default     static      bond2       11241        a6:e0:55:25:f3:b2           20 
2   14743  br_default     permanent   bond2       14743        48:b0:2d:ce:f9:6f 
3   954    br_default                 vxlan48     954          48:b0:2d:72:28:ff           10    None 
4   957    br_default                 vxlan48     957          48:b0:2d:a7:e2:6e           20    None 
5   957    br_default                 vxlan48     957          48:b0:2d:82:05:04           10    None 
6   974    br_default                 vxlan48     974          b6:4b:0f:ea:f2:02           10    None 
7   979    br_default                 vxlan48     979          44:38:39:22:bb:08           10    None  remote-dst: 10.10.20.1 
8   982    br_default                 vxlan48     982          44:38:39:22:bb:09           10    None  remote-dst: 10.10.20.2 
9   982    br_default                 vxlan48     982          ee:54:69:be:3a:3f           20    None 
10  982    br_default                 vxlan48     982          48:b0:2d:75:8e:7a           20    None 
11  984    br_default                 vxlan48     984          48:b0:2d:7f:a9:bd           20    None  remote-dst: 10.10.10.2 
12  984    br_default                 vxlan48     186          44:38:39:22:bb:07           20    None  remote-dst: 10.10.10.2 
13  984    br_default                 vxlan48     984          48:b0:2d:bc:7e:83           10    None  remote-dst: 10.10.10.2 
14  14743  br_default     permanent   vxlan48     14743        96:8b:4a:de:a2:71                 None 
15  979                   permanent   vxlan48     11           00:00:00:00:00:00  10             None  remote-dst: 10.10.10.2 
                                                                                                       remote-dst: 10.10.20.1 
                                                                                                       remote-dst: 10.10.20.2 
16  5      br_default     static      bond1       984          48:b0:2d:33:24:a3           10 
17  126    br_default     static      bond1       11237        42:20:47:91:95:a7           10 
18  14743  br_default     permanent   bond1       14743        48:b0:2d:3d:e9:84 
19                        permanent   br_default               00:00:5e:00:01:0a 
20  4359   br_default     permanent   br_default  4359         44:38:39:22:bb:06           10 
```
on leaf03:
```
cumulus@leaf03:mgmt:~$ net show bgp l2vpn evpn es 
ES Flags: B - bypass, L local, R remote, I inconsistent 
VTEP Flags: E ESR/Type-4, A active nexthop 
ESI                            Flags RD                    #VNIs    VTEPs 
03:00:00:00:00:00:aa:00:00:01  R     -                     1        10.10.10.1(A),10.10.10.2(A) 
03:00:00:00:00:00:aa:00:00:02  R     -                     1        10.10.10.1(A),10.10.10.2(A) 
03:00:00:00:00:00:bb:00:00:01  LR    10.10.20.1:3          1        10.10.20.2(EA) 
03:00:00:00:00:00:bb:00:00:02  LR    10.10.20.1:4          1        10.10.20.2(EA) 
cumulus@leaf03:mgmt:~$ net show bgp evpn vni 
Advertise Gateway Macip: Disabled 
Advertise SVI Macip: Disabled 
Advertise All VNI flag: Enabled 
BUM flooding: Head-end replication 
VXLAN flooding: Enabled 
Number of L2 VNIs: 4 
Number of L3 VNIs: 2 
Flags: * - Kernel 
  VNI        Type RD                    Import RT                 Export RT                 Tenant VRF 
  4001       L2   10.10.20.1:10         65201:4001                65201:4001               default 
* 20         L2   10.10.20.1:2          65201:20                  65201:20                 GREEN 
* 10         L2   10.10.20.1:7          65201:10                  65201:10                 RED 
  4002       L2   10.10.20.1:11         65201:4002                65201:4002               default 
* 4002       L3   10.10.20.1:5          65201:4002                65201:4002               GREEN 
* 4001       L3   10.10.20.1:6          65201:4001                65201:4001               RED 
cumulus@leaf03:mgmt:~$ nv show bridge domain br_default mac-table 
    age    bridge-domain  entry-type  interface   last-update  MAC address        src-vni  vlan  vni   Summary 
--  -----  -------------  ----------  ----------  -----------  -----------------  -------  ----  ----  ---------------------- 
0   4      br_default     static      bond1       1924         48:b0:2d:72:28:ff           10 
1   1927   br_default     static      bond1       1927         48:b0:2d:82:05:04           10 
2   3      br_default     static      bond1       466          b6:4b:0f:ea:f2:02           10 
3   10120  br_default     permanent   bond1       10120        48:b0:2d:7d:9c:74 
4   1949   br_default                 vxlan48     1949         44:38:39:22:bb:09           20    None  remote-dst: 10.10.20.2 
5   1949   br_default                 vxlan48     1949         48:b0:2d:7f:a9:bd           20    None  remote-dst: 10.10.10.2 
6   1949   br_default                 vxlan48     1949         44:38:39:22:bb:07           20    None  remote-dst: 10.10.10.2 
7   1949   br_default                 vxlan48     1949         48:b0:2d:bc:7e:83           10    None  remote-dst: 10.10.10.2 
8   1949   br_default                 vxlan48     1949         48:b0:2d:9d:31:ae           20    None 
9   1949   br_default                 vxlan48     1949         a6:e0:55:25:f3:b2           20    None 
10  1949   br_default                 vxlan48     1939         44:38:39:22:bb:06           20    None  remote-dst: 10.10.10.1 
11  1949   br_default                 vxlan48     466          42:20:47:91:95:a7           10    None 
12  1949   br_default                 vxlan48     1949         48:b0:2d:33:24:a3           10    None 
13  10120  br_default     permanent   vxlan48     10120        5e:cd:93:67:98:eb                 None 
14  1949                  permanent   vxlan48     941          00:00:00:00:00:00  20             None  remote-dst: 10.10.10.1 
                                                                                                       remote-dst: 10.10.10.2 
                                                                                                       remote-dst: 10.10.20.2 
15  1927   br_default     static      bond2       1927         48:b0:2d:a7:e2:6e           20 
16  4      br_default     static      bond2       1949         48:b0:2d:75:8e:7a           20 
17  158    br_default     static      bond2       1939         ee:54:69:be:3a:3f           20 
18  10120  br_default     permanent   bond2       10120        48:b0:2d:d5:d5:91 
19                        permanent   br_default               00:00:5e:00:01:14 
20  1950   br_default     permanent   br_default  1950         44:38:39:22:bb:08           10 
```
#### Testing
Please run the following script to start end to end ping that will ping over L2 interconnect

**Note:** This script sometimes fails due to the general state of AIR in that moment, if that occurs please re-create this lab environment from AIR Marketplace and try again.
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 1 -p
Running tests for evpn_l2_dci_backups
server01 | CHANGED | rc=0 >>
PING 192.168.1.110 (192.168.1.110) from 192.168.1.10 : 56(84) bytes of data.
64 bytes from 192.168.1.110: icmp_seq=1 ttl=64 time=3.69 ms
64 bytes from 192.168.1.110: icmp_seq=2 ttl=64 time=2.91 ms
64 bytes from 192.168.1.110: icmp_seq=3 ttl=64 time=3.07 ms
64 bytes from 192.168.1.110: icmp_seq=4 ttl=64 time=3.04 ms

--- 192.168.1.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3003ms
rtt min/avg/max/mdev = 2.919/3.183/3.695/0.303 ms
server01 | CHANGED | rc=0 >>
? (192.168.200.1) at 48:b0:2d:1d:c0:50 [ether] on eth0
? (192.168.1.1) at 00:00:5e:00:01:0a [ether] on bond0
? (192.168.200.250) at 48:b0:2d:8c:15:ee [ether] on eth0
? (192.168.1.2) at 48:b0:2d:a4:01:0e [ether] on bond0
? (192.168.1.3) at 48:b0:2d:6e:63:22 [ether] on bond0
? (192.168.1.110) at c2:aa:8c:78:6e:88 [ether] on bond0
server02 | CHANGED | rc=0 >>
PING 192.168.2.110 (192.168.2.110) from 192.168.2.10 : 56(84) bytes of data.
64 bytes from 192.168.2.110: icmp_seq=1 ttl=64 time=3.28 ms
64 bytes from 192.168.2.110: icmp_seq=2 ttl=64 time=2.88 ms
64 bytes from 192.168.2.110: icmp_seq=3 ttl=64 time=2.82 ms
64 bytes from 192.168.2.110: icmp_seq=4 ttl=64 time=2.82 ms

--- 192.168.2.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3003ms
rtt min/avg/max/mdev = 2.822/2.953/3.285/0.203 ms
server02 | CHANGED | rc=0 >>
? (192.168.200.250) at 48:b0:2d:8c:15:ee [ether] on eth0
? (192.168.2.1) at 00:00:5e:00:01:0a [ether] on bond0
? (192.168.2.110) at da:04:cf:c7:d7:45 [ether] on bond0
? (192.168.2.3) at 48:b0:2d:6e:63:22 [ether] on bond0
? (192.168.200.1) at 48:b0:2d:1d:c0:50 [ether] on eth0
? (192.168.2.2) at 48:b0:2d:a4:01:0e [ether] on bond0
```
### Layer-3 VRF stretch topology
In order to run this lab, you must run the following script with given arguments:
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 2 -R
```
on leaf01:
```
cumulus@leaf01:mgmt:~$ net show bgp vrf RED 
show bgp vrf RED ipv4 unicast 
============================= 
BGP table version is 57, local router ID is 10.10.10.1, vrf id 19 
Default local pref 100, local AS 65101 
Status codes:  s suppressed, d damped, h history, * valid, > best, = multipath, 
               i internal, r RIB-failure, S Stale, R Removed 
Nexthop codes: @NNN nexthop's vrf id, < announce-nh-self 
Origin codes:  i - IGP, e - EGP, ? - incomplete 
 
   Network          Next Hop            Metric LocPrf Weight Path 
*  192.168.1.0/24   10.10.10.2<                            0 65199 65102 ? 
*                   10.10.10.2<                            0 65199 65102 ? 
*>                  0.0.0.0                  0         32768 ? 
*  192.168.10.0/24  10.10.20.2<                            0 65199 65110 65210 65299 65202 ? 
*=                  10.10.20.2<                            0 65199 65110 65210 65299 65202 ? 
*>                  10.10.20.1<                            0 65199 65110 65210 65299 65201 ? 
*                   10.10.20.1<                            0 65199 65110 65210 65299 65201 ? 
 
Displayed  2 routes and 7 total paths 

show bgp vrf RED ipv6 unicast 
============================= 
No BGP prefixes displayed, 0 exist
cumulus@leaf01:mgmt:~$ net show route vrf RED 
show ip route vrf RED 
====================== 
Codes: K - kernel route, C - connected, S - static, R - RIP, 
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP, 
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP, 
       F - PBR, f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF RED: 
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 2d22h09m 
C * 192.168.1.0/24 [0/1024] is directly connected, vlan10-v0, 2d19h15m 
C>* 192.168.1.0/24 is directly connected, vlan10, 2d22h09m 
B>* 192.168.10.0/24 [20/0] via 10.10.20.1, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:02:56 
  *                        via 10.10.20.2, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:02:56 
  
show ipv6 route vrf RED 
======================== 
Codes: K - kernel route, C - connected, S - static, R - RIPng, 
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table, 
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR, 
       f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF RED: 
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 2d22h09m 
C * fe80::/64 is directly connected, vlan10-v0, 2d19h15m 
C * fe80::/64 is directly connected, vlan220_l3, 2d22h08m 
C>* fe80::/64 is directly connected, vlan10, 2d22h09m 
```
on leaf03:
```
cumulus@leaf03:mgmt:~$ net show bgp vrf RED 
show bgp vrf RED ipv4 unicast 
============================= 
BGP table version is 11, local router ID is 10.10.20.1, vrf id 19 
Default local pref 100, local AS 65201 
Status codes:  s suppressed, d damped, h history, * valid, > best, = multipath, 
               i internal, r RIB-failure, S Stale, R Removed 
Nexthop codes: @NNN nexthop's vrf id, < announce-nh-self 
Origin codes:  i - IGP, e - EGP, ? - incomplete 
 
   Network          Next Hop            Metric LocPrf Weight Path 
*  192.168.1.0/24   10.10.10.2<                            0 65299 65210 65110 65199 65102 ? 
*                   10.10.10.1<                            0 65299 65210 65110 65199 65101 ? 
*=                  10.10.10.2<                            0 65299 65210 65110 65199 65102 ? 
*>                  10.10.10.1<                            0 65299 65210 65110 65199 65101 ? 
*  192.168.10.0/24  10.10.20.2<                            0 65299 65202 ? 
*                   10.10.20.2<                            0 65299 65202 ? 
*>                  0.0.0.0                  0         32768 ? 
 
Displayed  2 routes and 7 total paths 
 
show bgp vrf RED ipv6 unicast 
============================= 
No BGP prefixes displayed, 0 exist

cumulus@leaf03:mgmt:~$ net show bgp vrf GREEN 
show bgp vrf GREEN ipv4 unicast 
=============================== 
BGP table version is 10, local router ID is 10.10.20.1, vrf id 13 
Default local pref 100, local AS 65201 
Status codes:  s suppressed, d damped, h history, * valid, > best, = multipath, 
               i internal, r RIB-failure, S Stale, R Removed 
Nexthop codes: @NNN nexthop's vrf id, < announce-nh-self 
Origin codes:  i - IGP, e - EGP, ? - incomplete 
 
   Network          Next Hop            Metric LocPrf Weight Path 
*  192.168.2.0/24   10.10.10.2<                            0 65299 65210 65110 65199 65102 ? 
*                   10.10.10.1<                            0 65299 65210 65110 65199 65101 ? 
*=                  10.10.10.2<                            0 65299 65210 65110 65199 65102 ? 
*>                  10.10.10.1<                            0 65299 65210 65110 65199 65101 ? 
*  192.168.20.0/24  10.10.20.2<                            0 65299 65202 ? 
*                   10.10.20.2<                            0 65299 65202 ? 
*>                  0.0.0.0                  0         32768 ? 
 
Displayed  2 routes and 7 total paths 
 
show bgp vrf GREEN ipv6 unicast 
=============================== 
No BGP prefixes displayed, 0 exist 

```
#### Testing
Please run the following script to start end to end ping that will ping over L3 interconnect

**Note:** This script sometimes fails due to the general state of AIR in that moment, if that occurs please re-create this lab environment from AIR Marketplace and try again.
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 2 -p
Running tests for evpn_l3_dci_backups
server01 | CHANGED | rc=0 >>
PING 192.168.10.110 (192.168.10.110) from 192.168.1.10 : 56(84) bytes of data.
64 bytes from 192.168.10.110: icmp_seq=1 ttl=62 time=4.01 ms
64 bytes from 192.168.10.110: icmp_seq=2 ttl=62 time=2.85 ms
64 bytes from 192.168.10.110: icmp_seq=3 ttl=62 time=3.03 ms
64 bytes from 192.168.10.110: icmp_seq=4 ttl=62 time=2.98 ms

--- 192.168.10.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3003ms
rtt min/avg/max/mdev = 2.851/3.220/4.016/0.467 ms
server01 | CHANGED | rc=0 >>
? (192.168.200.1) at 48:b0:2d:1d:c0:50 [ether] on eth0
? (192.168.1.1) at 00:00:5e:00:01:0a [ether] on bond0
? (192.168.200.250) at 48:b0:2d:8c:15:ee [ether] on eth0
? (192.168.1.2) at 48:b0:2d:a4:01:0e [ether] on bond0
? (192.168.1.3) at 48:b0:2d:6e:63:22 [ether] on bond0
? (192.168.1.110) at c2:aa:8c:78:6e:88 [ether] on bond0
server02 | CHANGED | rc=0 >>
PING 192.168.20.110 (192.168.20.110) from 192.168.2.10 : 56(84) bytes of data.
64 bytes from 192.168.20.110: icmp_seq=1 ttl=62 time=3.44 ms
64 bytes from 192.168.20.110: icmp_seq=2 ttl=62 time=2.81 ms
64 bytes from 192.168.20.110: icmp_seq=3 ttl=62 time=3.08 ms
64 bytes from 192.168.20.110: icmp_seq=4 ttl=62 time=3.00 ms

--- 192.168.20.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
rtt min/avg/max/mdev = 2.818/3.087/3.447/0.235 ms
server02 | CHANGED | rc=0 >>
? (192.168.200.250) at 48:b0:2d:8c:15:ee [ether] on eth0
? (192.168.2.1) at 00:00:5e:00:01:0a [ether] on bond0
? (192.168.2.110) at da:04:cf:c7:d7:45 [ether] on bond0
? (192.168.2.3) at 48:b0:2d:6e:63:22 [ether] on bond0
? (192.168.200.1) at 48:b0:2d:1d:c0:50 [ether] on eth0
? (192.168.2.2) at 48:b0:2d:a4:01:0e [ether] on bond0
```
### Layer-3 VRF stretch topology with route leaking
In order to run this lab, you must run the following script with given arguments:
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 3 -R
```
on borderleaf01:
```
cumulus@borderleaf01:mgmt:~$ net show route vrf RED 
show ip route vrf RED 
====================== 
Codes: K - kernel route, C - connected, S - static, R - RIP, 
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP, 
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP, 
       F - PBR, f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF RED: 
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 00:45:07 
B>* 192.168.1.0/24 [20/0] via 10.10.10.1, vlan220_l3 onlink, weight 1, 00:45:04 
  *                       via 10.10.10.2, vlan220_l3 onlink, weight 1, 00:45:04 
B>* 192.168.1.10/32 [20/0] via 10.10.10.1, vlan220_l3 onlink, weight 1, 00:45:04 
  *                        via 10.10.10.2, vlan220_l3 onlink, weight 1, 00:45:04 
B>* 192.168.2.0/24 [200/0] unreachable (blackhole), weight 1, 00:45:04 
B>* 192.168.2.10/32 [20/0] via 10.10.10.1, vxlan99 (vrf default) onlink, label 4002, weight 1, 00:45:04 
  *                        via 10.10.10.2, vxlan99 (vrf default) onlink, label 4002, weight 1, 00:45:04 
B>* 192.168.10.0/24 [20/0] via 10.10.20.11, vxlan99 (vrf default) onlink, label 5002, weight 1, 00:45:04 
B>* 192.168.20.0/24 [20/0] via 10.10.20.11, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:45:04 

show ipv6 route vrf RED 
======================== 
Codes: K - kernel route, C - connected, S - static, R - RIPng, 
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table, 
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR, 
       f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF RED: 
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 00:45:07 
C>* fe80::/64 is directly connected, vlan220_l3, 00:45:07
cumulus@borderleaf01:mgmt:~$ net show route vrf GREEN 
show ip route vrf GREEN 
======================== 
Codes: K - kernel route, C - connected, S - static, R - RIP, 
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP, 
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP, 
       F - PBR, f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF GREEN: 
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 00:45:12 
B>* 192.168.1.0/24 [200/0] unreachable (blackhole), weight 1, 00:45:09 
B>* 192.168.1.10/32 [20/0] via 10.10.10.1, vxlan99 (vrf default) onlink, label 4001, weight 1, 00:45:09 
  *                        via 10.10.10.2, vxlan99 (vrf default) onlink, label 4001, weight 1, 00:45:09 
B>* 192.168.2.0/24 [20/0] via 10.10.10.1, vlan370_l3 onlink, weight 1, 00:45:09 
  *                       via 10.10.10.2, vlan370_l3 onlink, weight 1, 00:45:09 
B>* 192.168.2.10/32 [20/0] via 10.10.10.1, vlan370_l3 onlink, weight 1, 00:45:09 
  *                        via 10.10.10.2, vlan370_l3 onlink, weight 1, 00:45:09 
B>* 192.168.10.0/24 [20/0] via 10.10.20.11, vxlan99 (vrf default) onlink, label 5002, weight 1, 00:45:09 
B>* 192.168.20.0/24 [20/0] via 10.10.20.11, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:45:09 

show ipv6 route vrf GREEN 
========================== 
Codes: K - kernel route, C - connected, S - static, R - RIPng, 
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table, 
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR, 
       f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF GREEN: 
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 00:45:12 
C>* fe80::/64 is directly connected, vlan370_l3, 00:45:12
```
on borderleaf04:
```
cumulus@borderleaf04:mgmt:~$ net show route vrf RED 
show ip route vrf RED 
====================== 
Codes: K - kernel route, C - connected, S - static, R - RIP, 
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP, 
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP, 
       F - PBR, f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF RED: 
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 1d03h32m 
B>* 192.168.1.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4002, weight 1, 00:41:52 
B>* 192.168.2.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4001, weight 1, 00:41:52 
B>* 192.168.10.0/24 [20/0] via 10.10.20.1, vlan220_l3 onlink, weight 1, 00:41:52 
  *                        via 10.10.20.2, vlan220_l3 onlink, weight 1, 00:41:52 
B>* 192.168.10.110/32 [20/0] via 10.10.20.1, vlan220_l3 onlink, weight 1, 00:41:52 
  *                          via 10.10.20.2, vlan220_l3 onlink, weight 1, 00:41:52 
B>* 192.168.20.0/24 [200/0] unreachable (blackhole), weight 1, 00:41:52 
B>* 192.168.20.110/32 [20/0] via 10.10.20.1, vxlan99 (vrf default) onlink, label 5002, weight 1, 00:41:52 
  *                          via 10.10.20.2, vxlan99 (vrf default) onlink, label 5002, weight 1, 00:41:52 

show ipv6 route vrf RED 
======================== 
Codes: K - kernel route, C - connected, S - static, R - RIPng, 
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table, 
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR, 
       f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF RED: 
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 1d03h32m 
C>* fe80::/64 is directly connected, vlan220_l3, 1d03h32m 

cumulus@borderleaf04:mgmt:~$ net show route vrf GREEN 
show ip route vrf GREEN 
======================== 
Codes: K - kernel route, C - connected, S - static, R - RIP, 
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP, 
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP, 
       F - PBR, f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF GREEN: 
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 1d03h32m 
B>* 192.168.1.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4002, weight 1, 00:41:57 
B>* 192.168.2.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4001, weight 1, 00:41:57 
B>* 192.168.10.0/24 [200/0] unreachable (blackhole), weight 1, 00:41:57 
B>* 192.168.10.110/32 [20/0] via 10.10.20.1, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:41:57 
  *                          via 10.10.20.2, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:41:57 
B>* 192.168.20.0/24 [20/0] via 10.10.20.1, vlan370_l3 onlink, weight 1, 00:41:57 
  *                        via 10.10.20.2, vlan370_l3 onlink, weight 1, 00:41:57 
B>* 192.168.20.110/32 [20/0] via 10.10.20.1, vlan370_l3 onlink, weight 1, 00:41:57 
  *                          via 10.10.20.2, vlan370_l3 onlink, weight 1, 00:41:57 

show ipv6 route vrf GREEN 
========================== 
Codes: K - kernel route, C - connected, S - static, R - RIPng, 
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table, 
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR, 
       f - OpenFabric, Z - FRR, 
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup 
       t - trapped, o - offload failure 
 
VRF GREEN: 
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 1d03h32m 
C>* fe80::/64 is directly connected, vlan370_l3, 1d03h32m

```
#### Testing
Please run the following script to start end to end ping that will ping over L3 interconnect with VRF route leaking

**Note:** This script sometimes fails due to the general state of AIR in that moment, if that occurs please re-create this lab environment from AIR Marketplace and try again.
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ./lab_setup.sh -t 3 -p
Running tests for evpn_l3_dci_route-leaking
server01 | CHANGED | rc=0 >>
PING 192.168.10.110 (192.168.10.110) from 192.168.1.10 : 56(84) bytes of data.
64 bytes from 192.168.10.110: icmp_seq=1 ttl=61 time=3.44 ms
64 bytes from 192.168.10.110: icmp_seq=2 ttl=61 time=2.72 ms
64 bytes from 192.168.10.110: icmp_seq=3 ttl=61 time=3.15 ms
64 bytes from 192.168.10.110: icmp_seq=4 ttl=61 time=2.67 ms

--- 192.168.10.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
rtt min/avg/max/mdev = 2.679/2.999/3.440/0.313 ms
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
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 13:30:31
C * 192.168.1.0/24 [0/1024] is directly connected, vlan10-v0, 13:30:31
C>* 192.168.1.0/24 is directly connected, vlan10, 13:30:31
B>* 192.168.2.0/24 [20/0] via 10.10.10.10, vlan220_l3 onlink, weight 1, 00:00:29
  *                       via 10.10.10.11, vlan220_l3 onlink, weight 1, 00:00:29
B>* 192.168.10.0/24 [20/0] via 10.10.20.10, vxlan99 (vrf default) onlink, label 5002, weight 1, 00:00:20
  *                        via 10.10.20.11, vxlan99 (vrf default) onlink, label 5002, weight 1, 00:00:20
B>* 192.168.20.0/24 [20/0] via 10.10.20.10, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:00:20
  *                        via 10.10.20.11, vxlan99 (vrf default) onlink, label 5001, weight 1, 00:00:20



show ipv6 route vrf RED
========================
Codes: K - kernel route, C - connected, S - static, R - RIPng,
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table,
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR,
       f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 13:30:31
C * fe80::/64 is directly connected, vlan220_l3, 13:30:29
C * fe80::/64 is directly connected, vlan10, 13:30:29
C>* fe80::/64 is directly connected, vlan10-v0, 13:30:31
server02 | CHANGED | rc=0 >>
PING 192.168.20.110 (192.168.20.110) from 192.168.2.10 : 56(84) bytes of data.
64 bytes from 192.168.20.110: icmp_seq=1 ttl=61 time=3.30 ms
64 bytes from 192.168.20.110: icmp_seq=2 ttl=61 time=3.29 ms
64 bytes from 192.168.20.110: icmp_seq=3 ttl=61 time=3.02 ms
64 bytes from 192.168.20.110: icmp_seq=4 ttl=61 time=3.36 ms

--- 192.168.20.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
rtt min/avg/max/mdev = 3.021/3.246/3.363/0.144 ms
server01 | CHANGED | rc=0 >>
PING 192.168.2.10 (192.168.2.10) from 192.168.1.10 : 56(84) bytes of data.
64 bytes from 192.168.2.10: icmp_seq=1 ttl=61 time=2.73 ms
64 bytes from 192.168.2.10: icmp_seq=2 ttl=61 time=2.38 ms
64 bytes from 192.168.2.10: icmp_seq=3 ttl=61 time=2.66 ms
64 bytes from 192.168.2.10: icmp_seq=4 ttl=61 time=2.44 ms

--- 192.168.2.10 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3005ms
rtt min/avg/max/mdev = 2.384/2.557/2.733/0.147 ms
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
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 13:30:41
B>* 192.168.1.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4002, weight 1, 00:00:31
  *                       via 10.10.10.11, vxlan99 (vrf default) onlink, label 4002, weight 1, 00:00:31
B>* 192.168.2.0/24 [20/0] via 10.10.10.10, vxlan99 (vrf default) onlink, label 4001, weight 1, 00:00:31
  *                       via 10.10.10.11, vxlan99 (vrf default) onlink, label 4001, weight 1, 00:00:31
C * 192.168.10.0/24 [0/1024] is directly connected, vlan1010-v0, 00:32:04
C>* 192.168.10.0/24 is directly connected, vlan1010, 00:32:04
B>* 192.168.20.0/24 [20/0] via 10.10.20.10, vlan220_l3 onlink, weight 1, 00:00:39
  *                        via 10.10.20.11, vlan220_l3 onlink, weight 1, 00:00:39



show ipv6 route vrf RED
========================
Codes: K - kernel route, C - connected, S - static, R - RIPng,
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table,
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR,
       f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 13:30:42
C * fe80::/64 is directly connected, vlan1010, 00:32:03
C * fe80::/64 is directly connected, vlan1010-v0, 00:32:05
C>* fe80::/64 is directly connected, vlan220_l3, 13:30:40
server02 | CHANGED | rc=0 >>
PING 192.168.10.110 (192.168.10.110) from 192.168.2.10 : 56(84) bytes of data.
64 bytes from 192.168.10.110: icmp_seq=1 ttl=61 time=3.42 ms
64 bytes from 192.168.10.110: icmp_seq=2 ttl=61 time=3.45 ms
64 bytes from 192.168.10.110: icmp_seq=3 ttl=61 time=3.43 ms
64 bytes from 192.168.10.110: icmp_seq=4 ttl=61 time=3.03 ms

--- 192.168.10.110 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
rtt min/avg/max/mdev = 3.033/3.338/3.458/0.176 ms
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