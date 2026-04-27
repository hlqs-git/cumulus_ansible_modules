<!-- AIR:tour -->

# Distributed EVPN Symmetric Routing

This environment demonstrates a best-practice configuration for deploying distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model. In this demo, we use the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) to set the [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration to present EVPN fabric with MLAG L2 redundancy on the ToR switches.

When using the symmetric model, each VTEP bridges and routes the traffic (ingress and egress). The layer 2 traffic is being bridged (VLAN-L2VNI) on the leaf ingress host port, then routed to special transit VNI which is used for all routed VXLAN traffic, called the L3VNI. All VXLAN traffic must be routed onto this L3VNI, tunneled across the layer 3 infrastructure, and routed off the L3VNI to the appropriate VLAN at the destination VTEP and ultimately bridged to the destination host.

In this model, the leaf switches only need to host the VLANs (mapped to VNIs) located on its rack and the L3VNI and its associated VLAN. This is because the ingress leaf switch doesn’t need to know the destination VNI. 

Multitenancy requires one L3VNI per VRF, and all switches participating in that VRF must be configured with the same L3VNI. The egress leaf uses the L3VNI to identify the VRF in which to route the packet.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.

## Features and Services

This demo includes the following features and services:

 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) L2 server redundancy 
 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundancy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * [Graceful-Restart](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-3/Border-Gateway-Protocol-BGP/Optional-BGP-Configuration/#graceful-bgp-restart)
 * [BFD](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-3/Bidirectional-Forwarding-Detection-BFD/)
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [Distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service

<!-- AIR:page -->

## Demo Topology Information 

### Devices

The topology consist of 10 switches running Cumulus Linux 5.11.0, 8 Ubuntu servers and 2 firewalls (Ubuntu).

| __Leaf__ | __Border__ | __Spine__ | __Server__ | __Firewall__ | 
| -------- | ---------- | --------- | ---------- | ------------ |
| leaf01   | border01   | spine01   | server01   | fw1          |
| leaf02   | border02   | spine02   | server02   | fw2          |
| leaf02   |            | spine03   | server03   |              |
| leaf04   |            | spine04   | server04   |              |
|          |            |           | server05   |              |
|          |            |           | server06   |              |
|          |            |           | server07   |              |
|          |            |           | server08   |              |

**Note:** `border01` and `border02` have no downlinks configuration. They are preconfigured only with VXLAN L2/L3 VNIs, BPG IPv4 and EVPN AF on the uplinks configuration to connect the rest of the topology. `server07`, `server08`, `fw1`, and `fw2` are connected to the border leaves and have no configuration either. They exist in the topology for your convenience if you want to try other technologies and configurations related to this EVPN environment. E.g. [Prefix-based Routing (EVPN Type-5)](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#prefix-based-routing), custom fw apps to route between VRFs, services running on the servers, etc. 

<!-- AIR:page -->

### IPAM

#### Hosts

| __Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__    |
| ---------   | ------------- | ------- | -------- | ----------------- |
| server01    | eth0          | mgmt.   |          | 192.168.200.10/24 |
|             | uplink        | RED     | 10       | 10.1.10.101/24    |
| server02    | eth0          | mgmt.   |          | 192.168.200.11/24 |
|             | uplink        | RED     | 20       | 10.1.20.102/24    |
| server03    | eth0          | mgmt.   |          | 192.168.200.12/24 |
|             | uplink        | BLUE    | 30       | 10.1.30.103/24    |
| server04    | eth0          | mgmt.   |          | 192.168.200.13/24 |
|             | uplink        | RED     | 10       | 10.1.10.104/24    |
| server05    | eth0          | mgmt.   |          | 192.168.200.14/24 |
|             | uplink        | RED     | 20       | 10.1.20.105/24    |
| server06    | eth0          | mgmt.   |          | 192.168.200.15/24 |
|             | uplink        | BLUE    | 30       | 10.1.30.106/24    |
| server07    | eth0          | mgmt.   |          | 192.168.200.18/24 |
| server08    | eth0          | mgmt.   |          | 192.168.200.19/24 |
| fw1         | eth0          | mgmt.   |          | 192.168.200.20/24 |
| fw2         | eth0          | mgmt.   |          | 192.168.200.21/24 |

#### Switches

| __Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__    |
| ---------   | ------------- | ------- | -------- | ----------------- |
| leaf01      | eth0          | mgmt.   |          | 192.168.200.6/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.2/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.2/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.2/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.1/32     |
|             | vxlan-anycast |         |          | 10.0.1.12/32      |
| leaf02      | eth0          | mgmt.   |          | 192.168.200.7/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.3/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.3/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.3/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.2/32     |
|             | vxlan-anycast |         |          | 10.0.1.12/32      |
| leaf03      | eth0          | mgmt.   |          | 192.168.200.8/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.4/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.4/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.4/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.3/32     |
|             | vxlan-anycast |         |          | 10.0.1.34/32      |
| leaf04      | eth0          | mgmt.   |          | 192.168.200.9/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.5/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.5/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.5/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.4/32     |
|             | vxlan-anycast |         |          | 10.0.1.34/32      |
| border01    | eth0          | mgmt.   |          | 192.168.200.16/24 |
|             | lo            | default |          | 10.10.10.63/32    |
|             | vxlan-anycast |         |          | 10.0.1.255/32     |
| border02    | eth0          | mgmt.   |          | 192.168.200.17/24 |
|             | lo            | default |          | 10.10.10.64/32    |
|             | vxlan-anycast |         |          | 10.0.1.255/32     |
| spine01     | eth0          | mgmt.   |          | 192.168.200.2/24  |
|             | lo            | default |          | 10.10.10.101/32   |
| spine02     | eth0          | mgmt.   |          | 192.168.200.3/24  |
|             | lo            | default |          | 10.10.10.102/32   |
| spine03     | eth0          | mgmt.   |          | 192.168.200.4/24  |
|             | lo            | default |          | 10.10.10.103/32   |
| spine04     | eth0          | mgmt.   |          | 192.168.200.5/24  |
|             | lo            | default |          | 10.10.10.104/32   |

Servers are configured to access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.

<!-- AIR:page -->

### Physical Connectivity

__Hostname__| __Local Port__ | __Remote Port__ | __Remote Device__ |
----------- | -------------- | --------------- | ----------------- |
| leaf01    | swp1           | eth1(uplink)    | server01          |
|           | swp2           | eth1(uplink)    | server02          |
|           | swp3           | eth1(uplink)    | server03          |
|           | swp49          | swp49           | leaf02            |
|           | swp50          | swp50           | leaf02            |
|           | swp51          | swp1            | spine01           |
|           | swp52          | swp1            | spine02           |
|           | swp53          | swp1            | spine03           |
|           | swp54          | swp1            | spine04           |
| leaf02    | swp1           | eth2(uplink)    | server01          |
|           | swp2           | eth2(uplink)    | server02          |
|           | swp3           | eth2(uplink)    | server03          |
|           | swp49          | swp49           | leaf01            |
|           | swp50          | swp50           | leaf01            |
|           | swp51          | swp2            | spine01           |
|           | swp52          | swp2            | spine02           |
|           | swp53          | swp2            | spine03           |
|           | swp54          | swp2            | spine04           |
| leaf03    | swp1           | eth1(uplink)    | server04          |
|           | swp2           | eth1(uplink)    | server05          |
|           | swp3           | eth1(uplink)    | server06          |
|           | swp49          | swp49           | leaf04            |
|           | swp50          | swp50           | leaf04            |
|           | swp51          | swp3            | spine01           |
|           | swp52          | swp3            | spine02           |
|           | swp53          | swp3            | spine03           |
|           | swp54          | swp3            | spine04           |
| leaf04    | swp1           | eth2(uplink)    | server04          |
|           | swp2           | eth2(uplink)    | server05          |
|           | swp3           | eth2(uplink)    | server06          |
|           | swp49          | swp49           | leaf03            |
|           | swp50          | swp50           | leaf03            |
|           | swp51          | swp4            | spine01           |
|           | swp52          | swp4            | spine02           |
|           | swp53          | swp4            | spine03           |
|           | swp54          | swp4            | spine04           |
| border01  | swp1           | eth1            | server07          |
|           | swp2           | eth1            | server08          |
|           | swp3           | eth1            | fw1               |
|           | swp4           | eth1            | fw2               |
|           | swp49          | swp49           | border02          |
|           | swp50          | swp50           | border02          |
|           | swp51          | swp5            | spine01           |
|           | swp52          | swp5            | spine02           |
|           | swp53          | swp5            | spine03           |
|           | swp54          | swp5            | spine04           |
| border02  | swp1           | eth2            | server07          |
|           | swp2           | eth2            | server08          |
|           | swp3           | eth2            | fw1               |
|           | swp4           | eth2            | fw2               |
|           | swp49          | swp49           | border01          |
|           | swp50          | swp50           | border01          |
|           | swp51          | swp6            | spine01           |
|           | swp52          | swp6            | spine02           |
|           | swp53          | swp6            | spine03           |
|           | swp54          | swp6            | spine04           |

<!-- AIR:page -->

## Demo Environment Access

All environment devices access are done via the jump server - `oob-mgmt-server`.

Use the default access credentials to login the `oob-mgmt-server`:
 - Username: ***ubuntu***
 - Password: ***nvidia***

***Note:*** *Once you first login, you must change the default password.*

You can use the web intergrated console or create an SSH service to access the `oob-mgmt-server` using any SSH client.  
For more information and step-by-step instructions, check out NVIDIA Air [Quick Start](https://docs.nvidia.com/networking-ethernet-software/guides/nvidia-air/Quick-Start/) guide.

Once you login the `oob-mgmt-server`, you can access any device in the topology using its hostname.

Login to the servers and firewalls using just the hostname - `ssh <hostname>` (all have the same username - `ubuntu`, which is identical to the `oob-mgmt-server` username).

Default server credentials are:  
 - Username: ***ubuntu***
 - Password: ***nvidia*** 

```bash
ubuntu@oob-mgmt-server:~$ ssh server01
```
Login to the switches using `cumulus` username - `ssh cumulus@<hostname>`. To ease the access, `cumulus` username was set to passwordless authentication from `oob-mgmt-server`. 

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
```
When logging in from other environment devices, use `ssh cumulus@<ip-address>`.

Default switch credentials are:  
 - Username: ***cumulus***
 - Password: ***Cumu1usLinux!*** 

<!-- AIR:page -->

## Connectivity and Configuration Validation 

### Server to Server Connectivity

As `server01`, `server02`, `server04`, and `server05` are in VRF `RED` and `server03`, and `server06` are in VRF `BLUE`, they cannot communicate unless some kind of VRF leaking technology used (you can use the fw for that). Thus, servers connectivity works only within the same VRF.

Log into `server01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server01
ubuntu@server01's password: 
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-164-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro


Expanded Security Maintenance for Applications is not enabled.

0 updates can be applied immediately.

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


The list of available updates is more than a week old.
To check for new updates run: sudo apt update

#########################################################
#      You are successfully logged in to: server01      #
#########################################################
```

Check `server04` reachability to validate L2 intra-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ ping 10.1.10.104 -c 3
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=2.54 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=1.33 ms
64 bytes from 10.1.10.104: icmp_seq=3 ttl=64 time=1.59 ms

--- 10.1.10.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.339/1.828/2.546/0.518 ms
```

Check `server02` and `server05` reachability to validate L3 inter-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ for srv in {20.102,20.105} ; do ping 10.1.${srv} -c 3; done
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=1.49 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=0.703 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=0.731 ms

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 0.703/0.975/1.491/0.365 ms
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
64 bytes from 10.1.20.105: icmp_seq=1 ttl=62 time=2.41 ms
64 bytes from 10.1.20.105: icmp_seq=2 ttl=62 time=1.55 ms
64 bytes from 10.1.20.105: icmp_seq=3 ttl=62 time=1.04 ms

--- 10.1.20.105 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.047/1.673/2.419/0.568 ms
```

Check `server03` and `server06` reachability to ensure that L3 inter-VLAN connectivity is not allowed between VRFs:
```bash
ubuntu@server01:~$ for srv in {30.103,30.106} ; do ping 10.1.${srv} -c 3; done
PING 10.1.30.103 (10.1.30.103) 56(84) bytes of data.
From 10.1.10.2 icmp_seq=1 Destination Host Unreachable
From 10.1.10.2 icmp_seq=2 Destination Host Unreachable
From 10.1.10.2 icmp_seq=3 Destination Host Unreachable

--- 10.1.30.103 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2047ms

PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
From 10.1.10.2 icmp_seq=1 Destination Host Unreachable
From 10.1.10.2 icmp_seq=2 Destination Host Unreachable
From 10.1.10.2 icmp_seq=3 Destination Host Unreachable

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2046ms
```

Login to `server03` and ping `server06` to validate L2 intra-VLAN connectivity in VRF `BLUE`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server03
ubuntu@server03's password: 
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-164-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro


Expanded Security Maintenance for Applications is not enabled.

0 updates can be applied immediately.

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


The list of available updates is more than a week old.
To check for new updates run: sudo apt update

#########################################################
#      You are successfully logged in to: server03      #
#########################################################
```
```bash
ubuntu@server03:~$ ping 10.1.30.106 -c 3
PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
64 bytes from 10.1.30.106: icmp_seq=1 ttl=64 time=2.32 ms
64 bytes from 10.1.30.106: icmp_seq=2 ttl=64 time=1.48 ms
64 bytes from 10.1.30.106: icmp_seq=3 ttl=64 time=1.42 ms

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.429/1.748/2.329/0.413 ms
```
<!-- AIR:page -->

### Switches Configuration 

Althought Cumulus Linux 5.11.0 uses NVUE `configuration` commands, still not all `show` commands were implemented. Thus, as for now, to verify switch configuration, present states and get information, you can use the old NCLU `show` commands. In future Cumulus releases, NCLU `show` commands will no longer be available and will be replaced with the new NVUE commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01` as a reference.  

Configuration of `leaf01`: 
```bash
cumulus@leaf01:mgmt:~$ nv config show
```
[Configuration backup](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.11/inventories/evpn_symmetric/config/leaf01/startup.yaml?ref_type=heads)

You can also check the exact CLI commands set into the system by using the `nv config show -o commands` command:
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands
```
[Configuration backup of nv set config](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.11/inventories/evpn_symmetric/config/leaf01/startup_set.yaml?ref_type=heads)


To view the startup-configuration, you can print the `startup.yaml` file by `cat /etc/nvue.d/startup.yaml`.

**Note:** NVUE is a declarative CLI that allows you to handle switch configuration as a regular Git repository. It uses a Git-based configuration engine to enable commit, revert, branch, stash and diff behaviors. Check out the [Configuration Management Commands](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/#configuration-management-commands) for more information.

<!-- AIR:page -->

### Protocols State

Verify bridge `br_default` is configured correctly:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default
Bridge info: 
    mac-address         : 44:38:39:22:01:0b
    type                : vlan-aware
    encap               : 802.1Q
    ageing              : 1800
    stp mode            : rstp
    vlan-vni-offset     : 0

Bridge Vlan Info :
untagged      tagged                                            
------------- ---------------------------------------------------
1             10,20,30,4006,4063

Bridge Port Info:
Port           State           
-------------- --------------- 
bond1          forwarding      
bond2          forwarding      
bond3          forwarding      
peerlink       forwarding      
vxlan48        forwarding     
```
Verify MLAG operational state:
```bash
cumulus@leaf01:mgmt:~$ nv show mlag
                operational                applied          
--------------  -------------------------  -----------------
enable          on                         on               
mac-address     44:38:39:be:ef:aa          44:38:39:BE:EF:AA
peer-ip         fe80::4ab0:2dff:fe89:119e  linklocal        
priority        1000                       1000             
init-delay      10                         10               
debug           off                        off              
[backup]        10.10.10.2                 10.10.10.2       
peer-priority   32768                                       
backup-active   True                                        
local-id        48:b0:2d:a0:7e:37                           
peer-id         48:b0:2d:89:11:9e                           
local-role      primary                                     
peer-role       secondary                                   
peer-interface  peerlink.4094                               
peer-alive      True                                        
backup-reason                                               
anycast-ip      10.0.1.12
```

Verify MLAG interfaces state:
```bash
cumulus@leaf01:mgmt:~$ nv show interface --view=mlag-cc
Interface  Parameter         LocalValue              PeerValue               Conflict
---------  ----------------  ----------------------  ----------------------  --------
bond1      clag-id           1                       1                       -       
           lacp-partner-mac  ba:ed:62:9b:ce:e3       ba:ed:62:9b:ce:e3       -       
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -       
           vlan-id           10                      10                      -       
           native-vlan       10                      10                      -       
           master            br_default              NOT-SYNCED              -       
           mtu               9216                    9216                    -       
           bridge-learning   yes                     yes                     -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -       
bond2      clag-id           2                       2                       -       
           lacp-partner-mac  be:74:a8:5a:cc:ff       be:74:a8:5a:cc:ff       -       
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -       
           vlan-id           20                      20                      -       
           native-vlan       20                      20                      -       
           master            br_default              NOT-SYNCED              -       
           mtu               9216                    9216                    -       
           bridge-learning   yes                     yes                     -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -       
bond3      clag-id           3                       3                       -       
           lacp-partner-mac  da:ab:a7:64:56:a3       da:ab:a7:64:56:a3       -       
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -       
           vlan-id           30                      30                      -       
           native-vlan       30                      30                      -       
           master            br_default              NOT-SYNCED              -       
           mtu               9216                    9216                    -       
           bridge-learning   yes                     yes                     -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -       
vxlan48    vxlan-intf        vxlan48                 vxlan48                 -       
           vni               10, 20, 30, 4001->4002  10, 20, 30, 4001->4002  -       
           vlan              10, 20, 30, 4006, 4063  10, 20, 30, 4006, 4063  -       
           master            br_default              NOT-SYNCED              -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -  
```
Verify that no configuration conflicts exist between the two MLAG peers:
```bash
cumulus@leaf01:mgmt:~$ nv show mlag consistency-checker global
Parameter               LocalValue                 PeerValue                  Conflict  Summary
----------------------  -------------------------  -------------------------  --------  -------
anycast-ip              10.0.1.12                  10.0.1.12                  -                
bridge-priority         32768                      32768                      -                
bridge-stp-mode         rstp                       rstp                       -                
bridge-stp-state        on                         on                         -                
bridge-type             vlan-aware                 vlan-aware                 -                
clag-pkg-version        1.6.0-cl5.12.0u3           1.6.0-cl5.12.0u3           -                
clag-protocol-version   1.7.0                      1.7.0                      -                
peer-ip                 fe80::4ab0:2dff:fe89:119e  fe80::4ab0:2dff:fe89:119e  -                
peerlink-bridge-member  Yes                        Yes                        -                
peerlink-mtu            9216                       9216                       -                
peerlink-native-vlan    1                          1                          -                
peerlink-vlans          1, 10, 20, 30              1, 10, 20, 30              -                
redirect2-enable        yes                        yes                        -                
system-mac              44:38:39:be:ef:aa          44:38:39:be:ef:aa          -   
```
```bash
cumulus@leaf01:mgmt:~$ nv show interface --view=mlag-cc
Interface  Parameter         LocalValue              PeerValue               Conflict
---------  ----------------  ----------------------  ----------------------  --------
bond1      clag-id           1                       1                       -       
           lacp-partner-mac  ba:ed:62:9b:ce:e3       ba:ed:62:9b:ce:e3       -       
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -       
           vlan-id           10                      10                      -       
           native-vlan       10                      10                      -       
           master            br_default              NOT-SYNCED              -       
           mtu               9216                    9216                    -       
           bridge-learning   yes                     yes                     -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -       
bond2      clag-id           2                       2                       -       
           lacp-partner-mac  be:74:a8:5a:cc:ff       be:74:a8:5a:cc:ff       -       
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -       
           vlan-id           20                      20                      -       
           native-vlan       20                      20                      -       
           master            br_default              NOT-SYNCED              -       
           mtu               9216                    9216                    -       
           bridge-learning   yes                     yes                     -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -       
bond3      clag-id           3                       3                       -       
           lacp-partner-mac  da:ab:a7:64:56:a3       da:ab:a7:64:56:a3       -       
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -       
           vlan-id           30                      30                      -       
           native-vlan       30                      30                      -       
           master            br_default              NOT-SYNCED              -       
           mtu               9216                    9216                    -       
           bridge-learning   yes                     yes                     -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -       
vxlan48    vxlan-intf        vxlan48                 vxlan48                 -       
           vni               10, 20, 30, 4001->4002  10, 20, 30, 4001->4002  -       
           vlan              10, 20, 30, 4006, 4063  10, 20, 30, 4006, 4063  -       
           master            br_default              NOT-SYNCED              -       
           bpdu-guard        on                      on                      -       
           restricted-role   no                      no                      -  
```
On any MLAG configuration change, Cumulus Linux automatically validates the corresponding parameters on both MLAG peers and takes action based on the type of conflict it sees. For every conflict, the `/var/log/clagd.log` file records a log message. For more information about MLAG consistency-checker and other MLAG validations, check out the [MLAG Troubleshooting](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#troubleshooting) section in Cumulus Linux documentation.

Verify NVE interface (VTEP) state and configuration:
```bash
cumulus@leaf01:mgmt:~$ nv show nve vxlan
                          operational  applied   
------------------------  -----------  ----------
enable                    on           on        
mac-learning              off          off       
port                      4789         4789      
arp-nd-suppress           on           on        
mtu                       9216         9216      
flooding                                         
  enable                  on           on        
  [head-end-replication]  evpn         evpn      
source                                           
  address                 10.10.10.1   10.10.10.1
mlag                                             
  shared-address          10.0.1.12    10.0.1.12 
encapsulation                                    
  dscp                                           
    action                derive       derive    
decapsulation                                    
  dscp                                           
    action                derive       derive 
```

Verify BGP peerings (IPv4 and EVPN AF):
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp sum'

IPv4 Unicast Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 27
RIB entries 25, using 4800 bytes of memory
Peers 5, using 99 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       388       388        0    0    0 00:11:05           12       13 N/A
spine01(swp51)        4      65100       471       443        0    0    0 00:07:37            8       13 N/A
spine02(swp52)        4      65100       398       388        0    0    0 00:11:05            8       13 N/A
spine03(swp53)        4      65100       460       439        0    0    0 00:07:39            9       13 N/A
spine04(swp54)        4      65100       426       388        0    0    0 00:11:05            8       13 N/A

Total number of neighbors 5

L2VPN EVPN Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 0
RIB entries 23, using 4416 bytes of memory
Peers 5, using 99 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       388       388        0    0    0 00:11:05           60       87 N/A
spine01(swp51)        4      65100       471       443        0    0    0 00:07:37           60       87 N/A
spine02(swp52)        4      65100       398       388        0    0    0 00:11:05           60       87 N/A
spine03(swp53)        4      65100       460       439        0    0    0 00:07:39           60       87 N/A
spine04(swp54)        4      65100       426       388        0    0    0 00:11:05           60       87 N/A

Total number of neighbors 5

cumulus@leaf01:mgmt:~$ nv show vrf default router bgp neighbor
                                                                                
AS - Remote Autonomous System, PeerEstablishedTime - Peer established time in   
UTC format, UpTime - Uptime in milliseconds, Afi-Safi - Address family, PfxSent 
- Transmitted prefix counter, PfxRcvd - Recieved prefix counter                 
                                                                                
Neighbor       AS     State        PeerEstablishedTime   UpTime   MsgRcvd  MsgSent  Afi-Safi      PfxSent  PfxRcvd
-------------  -----  -----------  --------------------  -------  -------  -------  ------------  -------  -------
peerlink.4094  65102  established  2026-04-27T07:05:25Z  1369000  551      551      ipv4-unicast  13       12     
                                                                                    l2vpn-evpn    87       60     
swp51          65100  established  2026-04-27T07:05:23Z  1369000  566      552      ipv4-unicast  13       8      
                                                                                    l2vpn-evpn    87       60     
swp52          65100  established  2026-04-27T07:05:23Z  1369000  566      552      ipv4-unicast  13       8      
                                                                                    l2vpn-evpn    87       60     
swp53          65100  established  2026-04-27T07:05:23Z  1369000  566      552      ipv4-unicast  13       8      
                                                                                    l2vpn-evpn    87       60     
swp54          65100  established  2026-04-27T07:05:23Z  1369000  566      552      ipv4-unicast  13       8      
                                                                                    l2vpn-evpn    87       60    
```
Verify EVPN VNI entries (use per VNI command):
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10
                   operational  applied
-----------------  -----------  -------
route-advertise                        
  svi-ip           off                 
  default-gateway  off                 
[remote-vtep]      10.0.1.34           
[remote-vtep]      10.10.10.2          
[remote-vtep]      10.10.10.3          
[remote-vtep]      10.10.10.4          
vlan               10                  
bridge-domain      br_default          
tenant-vrf         RED                 
vxlan-interface    vxlan48             
mac-count          10                  
host-count         12                  
remote-vtep-count  4                   
local-vtep         10.0.1.12 
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 20
                   operational  applied
-----------------  -----------  -------
route-advertise                        
  svi-ip           off                 
  default-gateway  off                 
[remote-vtep]      10.0.1.34           
[remote-vtep]      10.10.10.2          
[remote-vtep]      10.10.10.3          
[remote-vtep]      10.10.10.4          
vlan               20                  
bridge-domain      br_default          
tenant-vrf         RED                 
vxlan-interface    vxlan48             
mac-count          10                  
host-count         12                  
remote-vtep-count  4                   
local-vtep         10.0.1.12 
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 30
                   operational  applied
-----------------  -----------  -------
route-advertise                        
  svi-ip           off                 
  default-gateway  off                 
[remote-vtep]      10.0.1.34           
[remote-vtep]      10.10.10.2          
[remote-vtep]      10.10.10.3          
[remote-vtep]      10.10.10.4          
vlan               30                  
bridge-domain      br_default          
tenant-vrf         BLUE                
vxlan-interface    vxlan48             
mac-count          10                  
host-count         12                  
remote-vtep-count  4                   
local-vtep         10.0.1.12 
```
Or using the NCLU commands:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn vni'
Advertise Gateway Macip: Disabled
Advertise SVI Macip: Enabled
Advertise All VNI flag: Enabled
BUM flooding: Head-end replication
VXLAN flooding: Enabled
Number of L2 VNIs: 3
Number of L3 VNIs: 2
Flags: * - Kernel
  VNI        Type RD                    Import RT                 Export RT                 MAC-VRF Site-of-Origin    Tenant VRF                           
* 20         L2   10.10.10.1:4          65101:20                  65101:20                                            RED                                  
* 30         L2   10.10.10.1:5          65101:30                  65101:30                                            BLUE                                 
* 10         L2   10.10.10.1:6          65101:10                  65101:10                                            RED                                  
* 4002       L3   10.10.10.1:2          65101:4002                65101:4002                                          BLUE                                 
* 4001       L3   10.10.10.1:3          65101:4001                65101:4001                                          RED             
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show evpn vni'
VNI        Type VxLAN IF              # MACs   # ARPs   # Remote VTEPs  Tenant VRF      VLAN       BRIDGE                               
10         L2   vxlan48               10       12       4               RED             10         br_default                            
30         L2   vxlan48               10       12       4               BLUE            30         br_default                            
20         L2   vxlan48               10       12       4               RED             20         br_default                            
4001       L3   vxlan48               4        4        n/a             RED                                  
4002       L3   vxlan48               4        4        n/a             BLUE     

cumulus@leaf01:mgmt:~$ nv show evpn vni

NumMacs - Number of MACs (local and remote) known for this VNI, NumArps - Number
of ARPs (IPv4 and IPv6, local and remote) known for this VNI , NumRemVteps -
Number of Remote Vteps, Bridge - Bridge to which the vni belongs, Vlan - VLAN
assoicated to MAC

VNI  NumMacs  NumArps  NumRemVteps  TenantVrf  Bridge      Vlan
---  -------  -------  -----------  ---------  ----------  ----
10   10       12       4            RED        br_default  10  
20   10       12       4            RED        br_default  20  
30   10       12       4            BLUE       br_default  30  
```
Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  MAC address        vlan  interface   remote-dst  src-vni  entry-type    last-update  age    
--------  -----------------  ----  ----------  ----------  -------  ------------  -----------  -------
1         44:38:39:be:ef:34  4006  vxlan48                          extern_learn  0:10:55      0:10:55
2         44:38:39:be:ef:34  4063  vxlan48                          extern_learn  0:12:28      0:12:28
3         ae:1d:98:00:13:9a  10    vxlan48                          extern_learn  0:26:23      0:26:23
4         6e:40:33:f7:88:ef  20    vxlan48                          extern_learn  0:26:25      0:26:25
5         ba:26:87:34:3a:8d  30    vxlan48                          extern_learn  0:26:29      0:26:29
6         4a:b0:2d:6e:6d:20  10    vxlan48                          extern_learn  0:26:44      0:26:44
7         4a:b0:2d:ca:6a:e7  30    vxlan48                          extern_learn  0:26:44      0:26:44
8         4a:b0:2d:02:84:c8  20    vxlan48                          extern_learn  0:26:44      0:26:44
9         44:38:39:22:01:0c  4006  vxlan48                          extern_learn  0:26:45      0:26:45
10        44:38:39:22:01:0c  4063  vxlan48                          extern_learn  0:26:45      0:26:45
11        44:38:39:22:01:0e  4063  vxlan48                          extern_learn  0:26:45      0:26:45
12        44:38:39:22:01:0d  4063  vxlan48                          extern_learn  0:26:45      0:26:45
13        44:38:39:22:01:0e  4006  vxlan48                          extern_learn  0:26:45      0:26:45
14        44:38:39:22:01:0d  4006  vxlan48                          extern_learn  0:26:45      0:26:45
15        4a:b0:2d:63:b0:e1  10    vxlan48                          extern_learn  0:26:45      0:26:45
16        44:38:39:22:01:0e  10    vxlan48                          extern_learn  0:26:45      0:26:45
17        44:38:39:22:01:0d  10    vxlan48                          extern_learn  0:26:45      0:26:45
18        4a:b0:2d:86:31:3d  30    vxlan48                          extern_learn  0:26:45      0:26:45
19        44:38:39:22:01:0e  30    vxlan48                          extern_learn  0:26:45      0:26:45
20        44:38:39:22:01:0d  30    vxlan48                          extern_learn  0:26:45      0:26:45
21        4a:b0:2d:6b:40:85  20    vxlan48                          extern_learn  0:26:45      0:26:45
22        44:38:39:22:01:0e  20    vxlan48                          extern_learn  0:26:45      0:26:45
23        44:38:39:22:01:0d  20    vxlan48                          extern_learn  0:26:45      0:26:45
24        0e:e1:4f:f4:71:e6        vxlan48                          permanent     0:27:02      0:27:02
25        44:38:39:22:01:0e        vxlan48     10.10.10.4  4002     extern_learn  0:26:45      0:26:45
26        44:38:39:22:01:0e        vxlan48     10.10.10.4  4001     extern_learn  0:26:45      0:26:45
27        44:38:39:22:01:0e        vxlan48     10.0.1.34   20       extern_learn  0:26:45      0:26:45
28        00:00:00:00:00:00        vxlan48     10.0.1.34   20       permanent     0:26:45      0:12:19
29        4a:b0:2d:86:31:3d        vxlan48     10.0.1.34   30       extern_learn  0:26:45      0:26:45
30        4a:b0:2d:63:b0:e1        vxlan48     10.0.1.34   10       extern_learn  0:26:45      0:26:45
31        44:38:39:22:01:0c        vxlan48     10.10.10.2  4001     extern_learn  0:26:45      0:26:45
32        ba:26:87:34:3a:8d        vxlan48     10.0.1.34   30       extern_learn  0:26:29      0:26:29
33        44:38:39:22:01:0d        vxlan48     10.0.1.34   10       extern_learn  0:26:45      0:26:45
34        4a:b0:2d:6e:6d:20        vxlan48     10.0.1.34   10       extern_learn  0:26:44      0:26:44
35        6e:40:33:f7:88:ef        vxlan48     10.0.1.34   20       extern_learn  0:26:25      0:26:25
36        44:38:39:22:01:0d        vxlan48     10.0.1.34   20       extern_learn  0:26:45      0:26:45
37        44:38:39:22:01:0e        vxlan48     10.0.1.34   10       extern_learn  0:26:45      0:26:45
38        4a:b0:2d:02:84:c8        vxlan48     10.0.1.34   20       extern_learn  0:26:44      0:26:44
39        44:38:39:22:01:0e        vxlan48     10.0.1.34   30       extern_learn  0:26:45      0:26:45
40        44:38:39:22:01:0d        vxlan48     10.10.10.3  4001     extern_learn  0:26:45      0:26:45
41        00:00:00:00:00:00        vxlan48     10.0.1.34   30       permanent     0:26:45      0:26:24
42        4a:b0:2d:ca:6a:e7        vxlan48     10.0.1.34   30       extern_learn  0:26:44      0:26:44
43        44:38:39:be:ef:34        vxlan48     10.0.1.34   4002     extern_learn  0:10:55      0:10:55
44        44:38:39:22:01:0d        vxlan48     10.10.10.3  4002     extern_learn  0:26:45      0:26:45
45        44:38:39:22:01:0c        vxlan48     10.10.10.2  4002     extern_learn  0:26:45      0:26:45
46        44:38:39:be:ef:34        vxlan48     10.0.1.34   4001     extern_learn  0:12:28      0:12:28
47        00:00:00:00:00:00        vxlan48     10.0.1.34   10       permanent     0:26:45      0:26:45
48        ae:1d:98:00:13:9a        vxlan48     10.0.1.34   10       extern_learn  0:26:23      0:26:23
49        44:38:39:22:01:0d        vxlan48     10.0.1.34   30       extern_learn  0:26:45      0:26:45
50        4a:b0:2d:6b:40:85        vxlan48     10.0.1.34   20       extern_learn  0:26:45      0:26:45
51        be:74:a8:5a:cc:ff  20    bond2                                          0:00:07      0:26:30
52        4a:b0:2d:d0:d2:9a  20    bond2                                          0:02:02      0:26:34
53        4a:b0:2d:82:e9:54  20    bond2                                          0:00:11      0:26:42
54        48:b0:2d:df:29:b6        bond2                            permanent     0:27:02      0:27:02
55        ba:ed:62:9b:ce:e3  10    bond1                                          0:00:23      0:12:26
56        4a:b0:2d:fb:be:cc  10    bond1                                          0:02:02      0:26:34
57        4a:b0:2d:fb:0c:5b  10    bond1                                          0:00:11      0:26:42
58        48:b0:2d:f5:c4:15        bond1                            permanent     0:27:02      0:27:02
59        da:ab:a7:64:56:a3  30    bond3                                          0:01:11      0:10:53
60        4a:b0:2d:3a:01:d5  30    bond3                                          0:02:02      0:26:34
61        4a:b0:2d:ab:52:15  30    bond3                                          0:00:11      0:26:42
62        48:b0:2d:e6:69:b6        bond3                            permanent     0:27:02      0:27:02
63        44:38:39:22:01:0c  20    peerlink                         static        0:26:47      0:00:07
64        44:38:39:22:01:0c  10    peerlink                         static        0:26:47      0:00:23
65        44:38:39:22:01:0c  30    peerlink                         static        0:26:47      0:04:28
66        48:b0:2d:a0:7e:37  1     peerlink                         permanent     0:27:02      0:27:02
67        48:b0:2d:a0:7e:37        peerlink                         permanent     0:27:02      0:27:02
68        00:00:00:00:00:30        br_default                       permanent                         
69        44:38:39:be:ef:12        br_default                       permanent                         
70        00:00:00:00:00:10        br_default                       permanent                         
71        00:00:00:00:00:20        br_default                       permanent                         
72        44:38:39:be:ef:12  4063  br_default                       permanent     0:27:01      0:27:01
73        44:38:39:22:01:0b  4063  br_default                       permanent     0:27:01      0:27:01
74        00:00:00:00:00:20  20    br_default                       permanent     0:27:01      0:27:01
75        44:38:39:22:01:0b  20    br_default                       permanent     0:27:01      0:27:01
76        00:00:00:00:00:10  10    br_default                       permanent     0:27:01      0:27:01
77        44:38:39:22:01:0b  10    br_default                       permanent     0:27:01      0:27:01
78        44:38:39:be:ef:12  4006  br_default                       permanent     0:27:01      0:27:01
79        44:38:39:22:01:0b  4006  br_default                       permanent     0:27:01      0:27:01
80        00:00:00:00:00:30  30    br_default                       permanent     0:27:01      0:27:01
81        44:38:39:22:01:0b  30    br_default                       permanent     0:27:01      0:27:01
82        44:38:39:22:01:0b  1     br_default                       permanent     0:27:02      0:27:02
83        44:38:39:22:01:0b        br_default                       permanent     0:27:02      0:27:02
```

Verify neighbor (ARP) entries are being learned on the border leaves:
```bash
cumulus@leaf01:mgmt:~$ arp -n
Address                  HWtype  HWaddress           Flags Mask            Iface
10.1.30.103              ether   48:b0:2d:25:1b:db   C                     vlan30
192.168.200.250          ether   44:38:39:33:01:05   C                     eth0
10.1.20.3                ether   44:38:39:22:01:0c   CM                    vlan20
10.1.30.3                ether   44:38:39:22:01:0c   CM                    vlan30
169.254.0.1              ether   48:b0:2d:5e:09:6a   CM                    swp51
169.254.0.1              ether   48:b0:2d:5c:5e:68   CM                    swp54
10.1.20.102              ether   48:b0:2d:bc:b5:b1   C                     vlan20
169.254.0.1              ether   48:b0:2d:89:f4:5f   CM                    peerlink.4094
10.1.10.101              ether   48:b0:2d:34:86:1b   C                     vlan10-v0
192.168.200.1            ether   48:b0:2d:9f:64:0f   C                     eth0
169.254.0.1              ether   48:b0:2d:58:3a:c8   CM                    swp53
10.1.10.101              ether   48:b0:2d:34:86:1b   C                     vlan10
10.1.10.3                ether   44:38:39:22:01:0c   CM                    vlan10
169.254.0.1              ether   48:b0:2d:1d:3a:79   CM                    swp52
10.1.20.102              ether   48:b0:2d:bc:b5:b1   C                     vlan20-v0

```
Verify IPv4 routes are learned over L3VNI for inter-VLAN routed peers on VRFs RED and BLUE:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip route vrf RED'
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 00:17:46
C   10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 00:17:33
C>* 10.1.10.0/24 is directly connected, vlan10, 00:17:33
B>* 10.1.10.3/32 [20/0] via 10.10.10.2, vlan4063_l3 onlink, weight 1, 00:17:33
B>* 10.1.10.4/32 [20/0] via 10.10.10.3, vlan4063_l3 onlink, weight 1, 00:14:16
B>* 10.1.10.5/32 [20/0] via 10.10.10.4, vlan4063_l3 onlink, weight 1, 00:14:16
C   10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 00:17:33
C>* 10.1.20.0/24 is directly connected, vlan20, 00:17:33
B>* 10.1.20.3/32 [20/0] via 10.10.10.2, vlan4063_l3 onlink, weight 1, 00:17:33
B>* 10.1.20.4/32 [20/0] via 10.10.10.3, vlan4063_l3 onlink, weight 1, 00:14:16
B>* 10.1.20.5/32 [20/0] via 10.10.10.4, vlan4063_l3 onlink, weight 1, 00:14:16
cumulus@leaf01:mgmt:~$
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip route vrf BLUE'
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF BLUE:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 00:18:13
C   10.1.30.0/24 [0/1024] is directly connected, vlan30-v0, 00:18:00
C>* 10.1.30.0/24 is directly connected, vlan30, 00:18:00
B>* 10.1.30.3/32 [20/0] via 10.10.10.2, vlan4006_l3 onlink, weight 1, 00:18:00
B>* 10.1.30.4/32 [20/0] via 10.10.10.3, vlan4006_l3 onlink, weight 1, 00:14:43
B>* 10.1.30.5/32 [20/0] via 10.10.10.4, vlan4006_l3 onlink, weight 1, 00:14:43

```

Verify that the MAC address of the remote server is being populated into EVPN (only VNI 10 is shown for reference):

**Note:** The MAC addresses could be different in your simulation. Choose one of the remote MACs for the EVPN routes in the next command. In our example we used `4a:b0:2d:3f:16:ad`.

```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10 mac
                                                                                
LocMobSeq - local mobility sequence, RemMobSeq - remote mobility sequence,      
RemoteVtep - Remote Vtep address, Esi - Remote Esi                              
                                                                                
MAC address        Type    LocMobSeq  RemMobSeq  Interface  RemoteVtep  Esi
-----------------  ------  ---------  ---------  ---------  ----------  ---
4a:b0:2d:6e:6d:20  remote  0          0                     10.0.1.34      
4a:b0:2d:63:b0:e1  remote  0          0                     10.0.1.34      
4a:b0:2d:fb:0c:5b  local   0          0          bond1                     
4a:b0:2d:fb:be:cc  local   0          0          bond1                     
44:38:39:22:01:0b  local   0          0          vlan10                    
44:38:39:22:01:0c  local   0          0          peerlink                  
44:38:39:22:01:0d  remote  0          0                     10.0.1.34      
44:38:39:22:01:0e  remote  0          1                     10.0.1.34      
ae:1d:98:00:13:9a  remote  0          0                     10.0.1.34      
ba:ed:62:9b:ce:e3  local   0          0          bond1     
```
```bash
cumulus@leaf01:mgmt:~$  sudo vtysh -c 'show bgp l2vpn evpn route type 2' | grep 4a:b0:2d:63:b0:e1
*> [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.3:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.3:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.3:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.3:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.3:6
*> [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.4:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.4:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.4:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.4:6
*  [2]:[0]:[48]:[4a:b0:2d:63:b0:e1] RD 10.10.10.4:6

```

<!-- AIR:page -->

### SNMP 

Run `snmpget` from the `oob-mgmt-server` for the switch `hostname` and `version` MIBs:
```bash
ubuntu@oob-mgmt-server:~$ snmpget -v2c -c public 192.168.200.6 iso.3.6.1.2.1.1.5.0
iso.3.6.1.2.1.1.5.0 = STRING: "leaf01"
```
```bash
ubuntu@oob-mgmt-server:~$ snmpget -v2c -c public 192.168.200.6 iso.3.6.1.2.1.1.1.0
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.11.0 (Linux Kernel 5.11.079-1+cl5.11.0u25)"
```
You can examine all MIBs by running `snmpwalk` command:
```bash
ubuntu@oob-mgmt-server:~$ snmpwalk -v2c -c public 192.168.200.6 | head
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.11.0 (Linux Kernel 5.11.079-1+cl5.11.0u25)"
iso.3.6.1.2.1.1.2.0 = OID: iso.3.6.1.4.1.40310
iso.3.6.1.2.1.1.3.0 = Timeticks: (1777064) 4:56:10.64
iso.3.6.1.2.1.1.4.0 = STRING: "root"
iso.3.6.1.2.1.1.5.0 = STRING: "leaf01"
iso.3.6.1.2.1.1.6.0 = STRING: "Unknown"
iso.3.6.1.2.1.1.7.0 = INTEGER: 72
iso.3.6.1.2.1.1.8.0 = Timeticks: (2) 0:00:00.02
iso.3.6.1.2.1.1.9.1.2.1 = OID: iso.3.6.1.6.3.10.3.1.1
iso.3.6.1.2.1.1.9.1.2.2 = OID: iso.3.6.1.6.3.11.3.1.1
```
Check out all Cumulus-supported [MIBs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Supported-MIBs/).  

You can use MIB names instead of OIDs, which greatly improves the readability of the snmpd.conf file. You enable this by installing the `snmp-mibs-downloader`, which downloads SNMP MIBs to the switch before enabling traps. Check out the [MIB to OID Translation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP-Traps/#enable-mib-to-oid-translation) tool for more information.

### Syslog

Check that the switches send syslog messages to the syslog server (`oob-mgmt-server`):
```bash
ubuntu@oob-mgmt-server:~$ sudo cat /var/log/syslog | grep 192.168.200.6
Sep 21 11:03:35 oob-mgmt-server dhcpd[2581]: DHCPOFFER on 192.168.200.6 to 44:38:39:22:01:01 via eth1
Sep 21 11:03:35 oob-mgmt-server dhcpd[2581]: DHCPREQUEST for 192.168.200.6 (192.168.200.1) from 44:38:39:22:01:01 via eth1
Sep 21 11:03:35 oob-mgmt-server dhcpd[2581]: DHCPACK on 192.168.200.6 to 44:38:39:22:01:01 via eth1
...
```
Cumulus Linux sends logs through `rsyslog`, which writes them to files in the local `/var/log` directory. There are default rules in the `/etc/rsyslog.d/` directory such as `10-rules.conf`, `20-clagd.conf`, `22-linkstate.conf` and more. Check out [Syslog documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-511/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) for more information.
For Syslog server configuration, you can check out the [RSyslog official documentation](https://www.rsyslog.com/doc/master/).

<!-- AIR:page -->

## Automation

In case you want to make configueration changes or re-apply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook (fully/specific roles) stored on the `oob-mgmt-server`. 

1. Login to the `oob-mgmt-server`
2. Enter to the `Cumulus-Linux-demo` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd Cumulus-Linux-demo/
```
3. Make sure you are on the `evpn_demo_nvue_5.11` branch:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git status | grep evpn_demo_nvue_5.11
On branch evpn_demo_nvue_5.11
Your branch is up to date with 'origin/evpn_demo_nvue_5.11'.
```
*In case you are on another branch, use the `git checkout` command to move the `evpn_demo_nvue_5.11` branch*
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git checkout evpn_demo_nvue_5.11
```
4. Verify `oob-mgmt-server` still can connect to all topology devices using the ansible `ping` module:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible pod1 -i inventories/evpn_symmetric/hosts -m ping
fw1 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine04 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine03 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
fw2 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
border01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
border02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf04 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf03 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server03 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server04 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server05 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server06 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server08 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server07 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
```
5. Run `nvue.yaml` ansible playbook to deploy the demo on the fabric:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in the `config/` folder of the inventory 
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ cd inventories/evpn_symmetric/config
```

<!-- AIR:tour -->
