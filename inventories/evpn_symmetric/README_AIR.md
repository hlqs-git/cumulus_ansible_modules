<!-- AIR:tour -->

# Topology

![air_simulation](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.x/CL_demo_reference_topology.png?ref_type=heads&inline=false) 

# Distributed EVPN Symmetric Routing

This environment demonstrates a best-practice configuration for deploying distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model. In this demo, we use the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) to set the [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration to present EVPN fabric with MLAG L2 redundancy on the ToR switches.

When using the symmetric model, each VTEP bridges and routes the traffic (ingress and egress). The layer 2 traffic is being bridged (VLAN-L2VNI) on the leaf ingress host port, then routed to special transit VNI which is used for all routed VXLAN traffic, called the L3VNI. All VXLAN traffic must be routed onto this L3VNI, tunneled across the layer 3 infrastructure, and routed off the L3VNI to the appropriate VLAN at the destination VTEP and ultimately bridged to the destination host.

In this model, the leaf switches only need to host the VLANs (mapped to VNIs) located on its rack and the L3VNI and its associated VLAN. This is because the ingress leaf switch doesn’t need to know the destination VNI. 

Multitenancy requires one L3VNI per VRF, and all switches participating in that VRF must be configured with the same L3VNI. The egress leaf uses the L3VNI to identify the VRF in which to route the packet.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.

## Features and Services

This demo includes the following features and services:

 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) L2 server redundancy 
 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundancy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * [Graceful-Restart](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-3/Border-Gateway-Protocol-BGP/Optional-BGP-Configuration/#graceful-bgp-restart)
 * [BFD](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-3/Bidirectional-Forwarding-Detection-BFD/)
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [Distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service

<!-- AIR:page -->

## Demo Topology Information 

### Devices

The topology consist of 10 switches running Cumulus Linux 5.15.0, 8 Ubuntu servers and 2 firewalls (Ubuntu).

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

**Note:** `border01` and `border02` have no downlinks configuration. They are preconfigured only with VXLAN L2/L3 VNIs, BPG IPv4 and EVPN AF on the uplinks configuration to connect the rest of the topology. `server07`, `server08`, `fw1`, and `fw2` are connected to the border leaves and have no configuration either. They exist in the topology for your convenience if you want to try other technologies and configurations related to this EVPN environment. E.g. [Prefix-based Routing (EVPN Type-5)](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#prefix-based-routing), custom fw apps to route between VRFs, services running on the servers, etc. 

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
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-124-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro


Expanded Security Maintenance for Applications is not enabled.

189 updates can be applied immediately.
143 of these updates are standard security updates.
To see these additional updates run: apt list --upgradable

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


The list of available updates is more than a week old.
To check for new updates run: sudo apt update

#########################################################
#      You are successfully logged in to: server01      #
#########################################################
Last login: Tue Aug 26 12:21:52 2025 from 192.168.200.1
ubuntu@server01:~$ 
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
ubuntu@server01:~$ for srv in 20.102 20.105; do ping 10.1.$srv -c 3; done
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
ubuntu@server01:~$ for srv in 30.103 30.106 ; do ping 10.1.$srv -c 3; done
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
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-124-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro


Expanded Security Maintenance for Applications is not enabled.

189 updates can be applied immediately.
143 of these updates are standard security updates.
To see these additional updates run: apt list --upgradable

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


The list of available updates is more than a week old.
To check for new updates run: sudo apt update

#########################################################
#      You are successfully logged in to: server03      #
#########################################################
Last login: Tue Aug 26 12:21:52 2025 from 192.168.200.1
ubuntu@server03:~$ 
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

Although Cumulus Linux 5.15.0 uses NVUE configuration commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01` as a reference.  

Configuration of `leaf01`: 
```bash
cumulus@leaf01:mgmt:~$ nv config show
```
[Configuration backup](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/blob/evpn_demo_nvue_5.x/inventories/evpn_centralized/config/leaf01/etc/nvue.d/startup.yaml)

You can also check the exact CLI commands set into the system by using the `nv config show -o commands` command:
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands
```
[Configuration backup of nv set config](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/blob/evpn_demo_nvue_5.x/inventories/evpn_centralized/config/leaf01/startup_set.yaml)

To view the startup-configuration, you can print the `startup.yaml` file by `sudo cat /etc/nvue.d/startup.yaml`.


**Note:** NVUE is a declarative CLI that allows you to handle switch configuration as a regular Git repository. It uses a Git-based configuration engine to enable commit, revert, branch, stash and diff behaviors. Check out the [Configuration Management Commands](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/#configuration-management-commands) for more information.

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
                operational               applied
--------------  ------------------------  -----------------
state           enabled                   enabled
mac-address     44:38:39:be:ef:aa         44:38:39:BE:EF:AA
peer-ip         fe80::4ab0:2dff:fe74:412  linklocal
priority        1000                      1000
init-delay      10                        10
debug           disabled                  disabled
[backup]        10.10.10.2                10.10.10.2
peer-priority   32768
backup-active   True
local-id        48:b0:2d:7b:ee:68
peer-id         48:b0:2d:74:04:12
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
           lacp-partner-mac  ca:cd:c4:55:6c:67       ca:cd:c4:55:6c:67       -
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -
           vlan-id           10                      10                      -
           native-vlan       10                      10                      -
           master            br_default              NOT-SYNCED              -
           mtu               9216                    9216                    -
           bridge-learning   yes                     yes                     -
           bpdu-guard        on                      on                      -
           restricted-role   no                      no                      -
bond2      clag-id           2                       2                       -
           lacp-partner-mac  5a:e4:68:b6:cc:f7       5a:e4:68:b6:cc:f7       -
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -
           vlan-id           20                      20                      -
           native-vlan       20                      20                      -
           master            br_default              NOT-SYNCED              -
           mtu               9216                    9216                    -
           bridge-learning   yes                     yes                     -
           bpdu-guard        on                      on                      -
           restricted-role   no                      no                      -
bond3      clag-id           3                       3                       -
           lacp-partner-mac  2e:47:4b:40:ab:b4       2e:47:4b:40:ab:b4       -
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
Parameter               LocalValue                PeerValue                 Conflict  Summary
----------------------  ------------------------  ------------------------  --------  -------
anycast-ip              10.0.1.12                 10.0.1.12                 -            
bridge-priority         32768                     32768                     -            
bridge-stp-mode         rstp                      rstp                      -            
bridge-stp-state        on                        on                        -            
bridge-type             vlan-aware                vlan-aware                -            
clag-pkg-version        1.6.0-cl5.15.0u7          1.6.0-cl5.15.0u7          -            
clag-protocol-version   1.8.0                     1.8.0                     -            
peer-ip                 fe80::4ab0:2dff:fe74:412  fe80::4ab0:2dff:fe74:412  -            
peerlink-bridge-member  Yes                       Yes                       -            
peerlink-mtu            9216                      9216                      -            
peerlink-native-vlan    1                         1                         -            
peerlink-vlans          1, 10, 20, 30             1, 10, 20, 30             -            
redirect2-enable        yes                       yes                       -            
system-mac              44:38:39:be:ef:aa         44:38:39:be:ef:aa         -            
```
```bash
cumulus@leaf01:mgmt:~$ nv show interface --view=mlag-cc
Interface  Parameter         LocalValue              PeerValue               Conflict
---------  ----------------  ----------------------  ----------------------  --------
bond1      clag-id           1                       1                       -
           lacp-partner-mac  ca:cd:c4:55:6c:67       ca:cd:c4:55:6c:67       -
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -
           vlan-id           10                      10                      -
           native-vlan       10                      10                      -
           master            br_default              NOT-SYNCED              -
           mtu               9216                    9216                    -
           bridge-learning   yes                     yes                     -
           bpdu-guard        on                      on                      -
           restricted-role   no                      no                      -
bond2      clag-id           2                       2                       -
           lacp-partner-mac  5a:e4:68:b6:cc:f7       5a:e4:68:b6:cc:f7       -
           lacp-actor-mac    44:38:39:be:ef:aa       44:38:39:be:ef:aa       -
           vlan-id           20                      20                      -
           native-vlan       20                      20                      -
           master            br_default              NOT-SYNCED              -
           mtu               9216                    9216                    -
           bridge-learning   yes                     yes                     -
           bpdu-guard        on                      on                      -
           restricted-role   no                      no                      -
bond3      clag-id           3                       3                       -
           lacp-partner-mac  2e:47:4b:40:ab:b4       2e:47:4b:40:ab:b4       -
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
On any MLAG configuration change, Cumulus Linux automatically validates the corresponding parameters on both MLAG peers and takes action based on the type of conflict it sees. For every conflict, the `/var/log/clagd.log` file records a log message. For more information about MLAG consistency-checker and other MLAG validations, check out the [MLAG Troubleshooting](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#troubleshooting) section in Cumulus Linux documentation.

Verify NVE interface (VTEP) state and configuration:
```bash
cumulus@leaf01:mgmt:~$ nv show nve vxlan
                          operational  applied
------------------------  -----------  ----------
state                     enabled      enabled
mac-learning              disabled     disabled
port                      4789         4789
arp-nd-suppress           enabled      enabled
mtu                       9216         9216
flooding
  state                   enabled      enabled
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
[sudo] password for cumulus:

IPv4 Unicast Summary:
BGP router identifier 10.10.10.1, local AS number 65101 VRF default vrf-id 0
BGP table version 70
RIB entries 25, using 3200 bytes of memory
Peers 5, using 100 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102      2390      2393       70    0    0 01:48:43           12       13 FRRouting/10.0.3
spine01(swp51)        4      65100      2340      2340       70    0    0 01:51:14            8       13 FRRouting/10.0.3
spine02(swp52)        4      65100      2364      2340       70    0    0 01:51:14            8       13 FRRouting/10.0.3
spine03(swp53)        4      65100      2355      2340       70    0    0 01:51:14            8       13 FRRouting/10.0.3
spine04(swp54)        4      65100      2355      2340       70    0    0 01:51:14            8       13 FRRouting/10.0.3

Total number of neighbors 5

L2VPN EVPN Summary:
BGP router identifier 10.10.10.1, local AS number 65101 VRF default vrf-id 0
BGP table version 0
RIB entries 23, using 2944 bytes of memory
Peers 5, using 100 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102      2390      2393       19    0    0 01:48:43           60       87 FRRouting/10.0.3
spine01(swp51)        4      65100      2340      2340       19    0    0 01:51:14           60       87 FRRouting/10.0.3
spine02(swp52)        4      65100      2364      2340       19    0    0 01:51:14           60       87 FRRouting/10.0.3
spine03(swp53)        4      65100      2355      2340       19    0    0 01:51:14           60       87 FRRouting/10.0.3
spine04(swp54)        4      65100      2355      2340       19    0    0 01:51:14           60       87 FRRouting/10.0.3

Total number of neighbors 5


cumulus@leaf01:mgmt:~$ nv show vrf default router bgp neighbor

AS - Remote Autonomous System, Uptime - BGP session up time, ResetTime - Last
connection reset time, Afi-Safi - Address family, PfxSent - Transmitted prefix
counter, PfxRcvd - Recieved prefix counter

Neighbor       AS     State        Uptime   ResetTime  MsgRcvd  MsgSent  Afi-Safi      PfxSent  PfxRcvd
-------------  -----  -----------  -------  ---------  -------  -------  ------------  -------  -------
peerlink.4094  65102  established  1:49:29  1:49:30    2405     2408     ipv4-unicast  13       12
                                                                         l2vpn-evpn    87       60
swp51          65100  established  1:52:00  1:52:01    2355     2355     ipv4-unicast  13       8
                                                                         l2vpn-evpn    87       60
swp52          65100  established  1:52:00  1:52:01    2379     2355     ipv4-unicast  13       8
                                                                         l2vpn-evpn    87       60
swp53          65100  established  1:52:00  1:52:01    2370     2355     ipv4-unicast  13       8
                                                                         l2vpn-evpn    87       60
swp54          65100  established  1:52:00  1:52:01    2370     2355     ipv4-unicast  13       8
                                                                         l2vpn-evpn    87       60

```
Verify EVPN VNI entries (use per VNI command):
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10
                   operational  applied
-----------------  -----------  -------
route-advertise
  svi-ip           disabled
  default-gateway  disabled
route-target
  [both]           65101:10
[remote-vtep]      10.0.1.34
[remote-vtep]      10.10.10.2
[remote-vtep]      10.10.10.3
[remote-vtep]      10.10.10.4
vlan               10
bridge-domain      br_default
tenant-vrf         RED
vxlan-interface    vxlan48
mac-count          10
host-count         13
remote-vtep-count  4
local-vtep         10.0.1.12
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 20
                   operational  applied
-----------------  -----------  -------
route-advertise
  svi-ip           disabled
  default-gateway  disabled
route-target
  [both]           65101:20
[remote-vtep]      10.0.1.34
[remote-vtep]      10.10.10.2
[remote-vtep]      10.10.10.3
[remote-vtep]      10.10.10.4
vlan               20
bridge-domain      br_default
tenant-vrf         RED
vxlan-interface    vxlan48
mac-count          10
host-count         13
remote-vtep-count  4
local-vtep         10.0.1.12
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 30
                   operational  applied
-----------------  -----------  -------
route-advertise
  svi-ip           disabled
  default-gateway  disabled
route-target
  [both]           65101:30
[remote-vtep]      10.0.1.34
[remote-vtep]      10.10.10.2
[remote-vtep]      10.10.10.3
[remote-vtep]      10.10.10.4
vlan               30
bridge-domain      br_default
tenant-vrf         BLUE
vxlan-interface    vxlan48
mac-count          10
host-count         13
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
cumulus@leaf01:mgmt:~$ nv show evpn vni

NumMacs - Number of MACs (local and remote) known for this VNI, NumArps - Number
of ARPs (IPv4 and IPv6, local and remote) known for this VNI , NumRemVteps -
Number of Remote Vteps, Bridge - Bridge to which the vni belongs, Vlan - VLAN
assoicated to MAC

VNI  NumMacs  NumArps  NumRemVteps  TenantVrf  Bridge      Vlan
---  -------  -------  -----------  ---------  ----------  ----
10   10       13       4            RED        br_default  10
20   10       13       4            RED        br_default  20
30   10       13       4            BLUE       br_default  30

```
Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  MAC address        vlan  interface   remote-dst  src-vni  entry-type    last-update  age
--------  -----------------  ----  ----------  ----------  -------  ------------  -----------  -------
1         44:38:39:22:01:0c  20    peerlink                         static        0:03:52      1:55:08
2         44:38:39:22:01:0c  10    peerlink                         static        1:55:08      1:55:08
3         44:38:39:22:01:0c  30    peerlink                         static        0:02:08      1:55:08
4         48:b0:2d:7b:ee:68        peerlink                         permanent     1:55:24      1:55:24
5         44:38:39:be:ef:34  4006  vxlan48                          extern_learn  1:52:51      1:52:51
6         44:38:39:be:ef:34  4063  vxlan48                          extern_learn  1:52:51      1:52:51
7         42:39:34:4c:a3:28  30    vxlan48                          extern_learn  0:12:02      1:54:16
8         3e:c5:77:2c:14:1a  20    vxlan48                          extern_learn  1:54:16      1:54:16
9         a2:f4:8a:29:3f:59  10    vxlan48                          extern_learn  0:17:18      1:54:17
10        48:b0:2d:7b:5d:25  30    vxlan48                          extern_learn  1:54:19      1:54:19
11        48:b0:2d:11:48:61  30    vxlan48                          extern_learn  1:54:19      1:54:19
12        48:b0:2d:03:5e:36  20    vxlan48                          extern_learn  1:54:19      1:54:19
13        48:b0:2d:d7:ab:7e  20    vxlan48                          extern_learn  1:54:19      1:54:19
14        48:b0:2d:7c:93:5e  10    vxlan48                          extern_learn  1:54:19      1:54:19
15        48:b0:2d:f5:ad:ca  10    vxlan48                          extern_learn  1:54:19      1:54:19
16        44:38:39:22:01:0d  20    vxlan48                          extern_learn  1:55:08      1:55:08
17        44:38:39:22:01:0d  30    vxlan48                          extern_learn  1:55:08      1:55:08
18        44:38:39:22:01:0d  10    vxlan48                          extern_learn  1:55:08      1:55:08
19        44:38:39:22:01:0d  4006  vxlan48                          extern_learn  1:55:08      1:55:08
20        44:38:39:22:01:0d  4063  vxlan48                          extern_learn  1:55:08      1:55:08
21        44:38:39:22:01:0c  4006  vxlan48                          extern_learn  1:55:08      1:55:08
22        44:38:39:22:01:0c  4063  vxlan48                          extern_learn  1:55:08      1:55:08
23        44:38:39:22:01:0e  20    vxlan48                          extern_learn  1:55:08      1:55:10
24        44:38:39:22:01:0e  30    vxlan48                          extern_learn  1:55:08      1:55:10
25        44:38:39:22:01:0e  10    vxlan48                          extern_learn  1:55:08      1:55:10
26        44:38:39:22:01:0e  4006  vxlan48                          extern_learn  1:55:10      1:55:10
27        44:38:39:22:01:0e  4063  vxlan48                          extern_learn  1:55:10      1:55:10
28        2a:75:e2:61:2c:cd        vxlan48                          permanent     1:55:24      1:55:24
29        00:00:00:00:00:00        vxlan48     10.0.1.34   10       permanent     1:52:51      1:55:08
30        44:38:39:22:01:0c        vxlan48     10.10.10.2  4001     extern_learn  1:55:08      1:55:08
31        44:38:39:22:01:0c        vxlan48     10.10.10.2  4002     extern_learn  1:55:08      1:55:08
32        44:38:39:be:ef:34        vxlan48     10.0.1.34   4002     extern_learn  1:52:51      1:52:51
33        44:38:39:22:01:0d        vxlan48     10.10.10.3  4002     extern_learn  1:55:08      1:55:08
34        3e:c5:77:2c:14:1a        vxlan48     10.0.1.34   20       extern_learn  1:54:16      1:54:16
35        48:b0:2d:7b:5d:25        vxlan48     10.0.1.34   30       extern_learn  1:54:19      1:54:19
36        44:38:39:22:01:0e        vxlan48     10.10.10.4  4002     extern_learn  1:55:10      1:55:10
37        44:38:39:22:01:0d        vxlan48     10.10.10.3  4001     extern_learn  1:55:08      1:55:08
38        44:38:39:22:01:0d        vxlan48     10.0.1.34   30       extern_learn  1:55:08      1:55:08
39        44:38:39:22:01:0d        vxlan48     10.0.1.34   10       extern_learn  1:55:08      1:55:08
40        44:38:39:22:01:0d        vxlan48     10.0.1.34   20       extern_learn  1:55:08      1:55:08
41        44:38:39:22:01:0e        vxlan48     10.0.1.34   30       extern_learn  1:55:10      1:55:10
42        a2:f4:8a:29:3f:59        vxlan48     10.0.1.34   10       extern_learn  0:17:18      1:54:17
43        42:39:34:4c:a3:28        vxlan48     10.0.1.34   30       extern_learn  0:12:02      1:54:16
44        48:b0:2d:03:5e:36        vxlan48     10.0.1.34   20       extern_learn  1:54:19      1:54:19
45        48:b0:2d:f5:ad:ca        vxlan48     10.0.1.34   10       extern_learn  1:54:19      1:54:19
46        48:b0:2d:d7:ab:7e        vxlan48     10.0.1.34   20       extern_learn  1:54:19      1:54:19
47        44:38:39:be:ef:34        vxlan48     10.0.1.34   4001     extern_learn  0:16:16      1:52:51
48        44:38:39:22:01:0e        vxlan48     10.10.10.4  4001     extern_learn  1:55:10      1:55:10
49        44:38:39:22:01:0e        vxlan48     10.0.1.34   20       extern_learn  1:55:10      1:55:10
50        00:00:00:00:00:00        vxlan48     10.0.1.34   20       permanent     0:46:05      1:55:08
51        48:b0:2d:11:48:61        vxlan48     10.0.1.34   30       extern_learn  1:54:19      1:54:19
52        00:00:00:00:00:00        vxlan48     10.0.1.34   30       permanent     1:52:51      1:55:08
53        48:b0:2d:7c:93:5e        vxlan48     10.0.1.34   10       extern_learn  1:54:19      1:54:19
54        44:38:39:22:01:0e        vxlan48     10.0.1.34   10       extern_learn  1:55:10      1:55:10
55        5a:e4:68:b6:cc:f7  20    bond2                                          1:54:17      0:02:11
56        48:b0:2d:b9:2b:a3  20    bond2                                          1:54:16      0:02:01
57        48:b0:2d:01:96:b6  20    bond2                                          1:54:19      0:00:06
58        48:b0:2d:e9:16:8f        bond2                            permanent     1:55:24      1:55:24
59        2e:47:4b:40:ab:b4  30    bond3                                          0:12:02      0:00:45
60        48:b0:2d:4a:1e:d4  30    bond3                                          1:54:14      0:02:01
61        48:b0:2d:fa:5c:d7  30    bond3                                          1:54:19      0:00:03
62        48:b0:2d:58:55:81        bond3                            permanent     1:55:24      1:55:24
63        ca:cd:c4:55:6c:67  10    bond1                                          0:17:18      0:01:33
64        48:b0:2d:fa:0a:d9  10    bond1                                          1:54:16      0:02:01
65        48:b0:2d:30:ed:1c  10    bond1                                          1:54:19      0:00:13
66        48:b0:2d:f4:51:56        bond1                            permanent     1:55:24      1:55:24
67        00:00:5e:00:01:30        br_default                       permanent            
68        44:38:39:be:ef:12        br_default                       permanent            
69        00:00:5e:00:01:10        br_default                       permanent            
70        00:00:5e:00:01:20        br_default                       permanent            
71        44:38:39:be:ef:12  4063  br_default                       permanent     1:55:24      1:55:24
72        44:38:39:22:01:0b  4063  br_default                       permanent     1:55:24      1:55:24
73        00:00:5e:00:01:20  20    br_default                       permanent     1:55:24      1:55:24
74        44:38:39:22:01:0b  20    br_default                       permanent     1:55:24      1:55:24
75        00:00:5e:00:01:10  10    br_default                       permanent     1:55:24      1:55:24
76        44:38:39:22:01:0b  10    br_default                       permanent     1:55:24      1:55:24
77        44:38:39:be:ef:12  4006  br_default                       permanent     1:55:24      1:55:24
78        44:38:39:22:01:0b  4006  br_default                       permanent     1:55:24      1:55:24
79        00:00:5e:00:01:30  30    br_default                       permanent     1:55:24      1:55:24
80        44:38:39:22:01:0b  30    br_default                       permanent     1:55:24      1:55:24
81        44:38:39:22:01:0b  1     br_default                       permanent     1:55:24      1:55:24
82        44:38:39:22:01:0b        br_default                       permanent     1:55:24      1:55:24
```

Verify neighbor (ARP) entries are being learned on the border leaves:
```bash
cumulus@leaf01:mgmt:~$ nv show interface neighbor
Interface     IP/IPV6                   LLADR(MAC)        Neighbor State Flag      Last Used
------------- ------------------------- ----------------- -------------- --------- ---------

eth0          192.168.200.1             48:b0:2d:2b:35:a8 reachable                0:44:51
              192.168.200.250           44:38:39:33:01:05 reachable                1:51:52
              192.168.200.251           48:b0:2d:00:00:01 stale                    1:54:01
              fe80::4ab0:2dff:fe00:1    48:b0:2d:00:00:01 reachable      router    0:00:32
peerlink.4094 169.254.0.1               48:b0:2d:74:04:12 permanent                1:54:01
              fe80::4ab0:2dff:fe74:412  48:b0:2d:74:04:12 reachable      router    1:56:29
swp51         169.254.0.1               48:b0:2d:13:01:8a permanent                1:54:01
              fe80::4ab0:2dff:fe13:18a  48:b0:2d:13:01:8a reachable      router    1:56:32
swp52         169.254.0.1               48:b0:2d:3b:a5:27 permanent                1:54:01
              fe80::4ab0:2dff:fe3b:a527 48:b0:2d:3b:a5:27 reachable      router    1:56:31
swp53         169.254.0.1               48:b0:2d:5a:c9:c0 permanent                1:54:01
              fe80::4ab0:2dff:fe5a:c9c0 48:b0:2d:5a:c9:c0 reachable      router    1:56:31
swp54         169.254.0.1               48:b0:2d:8a:f7:4a permanent                1:54:01
              fe80::4ab0:2dff:fe8a:f74a 48:b0:2d:8a:f7:4a reachable      router    1:56:30
vlan10        10.1.10.3                 44:38:39:22:01:0c permanent      ext_learn 1:54:01
              10.1.10.4                 44:38:39:22:01:0d noarp          ext_learn 1:56:18
              10.1.10.5                 44:38:39:22:01:0e noarp          ext_learn 1:56:20
              10.1.10.101               ca:cd:c4:55:6c:67 reachable                1:54:01
              10.1.10.104               a2:f4:8a:29:3f:59 noarp          ext_learn 1:54:01
              fe80::200:5eff:fe00:110   00:00:5e:00:01:10 reachable      router    1:53:02
              fe80::4638:39ff:fe22:10b  44:38:39:22:01:0b stale                    1:56:20
              fe80::4638:39ff:fe22:10c  44:38:39:22:01:0c permanent      ext_learn 1:54:01
              fe80::4638:39ff:fe22:10d  44:38:39:22:01:0d noarp          ext_learn 1:56:18
              fe80::4638:39ff:fe22:10e  44:38:39:22:01:0e noarp          ext_learn 1:56:20
              fe80::a0f4:8aff:fe29:3f59 a2:f4:8a:29:3f:59 noarp          ext_learn 1:55:21
              fe80::c8cd:c4ff:fe55:6c67 ca:cd:c4:55:6c:67 reachable                1:55:20
vlan10-v0     10.1.10.101               ca:cd:c4:55:6c:67 stale                    1:54:01
              fe80::a0f4:8aff:fe29:3f59 a2:f4:8a:29:3f:59 stale                    1:55:21
              fe80::c8cd:c4ff:fe55:6c67 ca:cd:c4:55:6c:67 stale                    1:55:21
vlan20        10.1.20.3                 44:38:39:22:01:0c permanent      ext_learn 1:54:01
              10.1.20.4                 44:38:39:22:01:0d noarp          ext_learn 1:56:18
              10.1.20.5                 44:38:39:22:01:0e noarp          ext_learn 1:56:20
              10.1.20.102               5a:e4:68:b6:cc:f7 reachable                1:54:01
              10.1.20.105               3e:c5:77:2c:14:1a noarp          ext_learn 1:54:01
              fe80::3cc5:77ff:fe2c:141a 3e:c5:77:2c:14:1a noarp          ext_learn 1:55:21
              fe80::58e4:68ff:feb6:ccf7 5a:e4:68:b6:cc:f7 reachable                1:55:20
              fe80::200:5eff:fe00:120   00:00:5e:00:01:20 reachable      router    1:52:48
              fe80::4638:39ff:fe22:10b  44:38:39:22:01:0b stale                    1:56:20
              fe80::4638:39ff:fe22:10c  44:38:39:22:01:0c permanent      ext_learn 1:54:01
              fe80::4638:39ff:fe22:10d  44:38:39:22:01:0d noarp          ext_learn 1:56:18
              fe80::4638:39ff:fe22:10e  44:38:39:22:01:0e noarp          ext_learn 1:56:20
vlan20-v0     10.1.20.102               5a:e4:68:b6:cc:f7 stale                    1:54:01
              fe80::3cc5:77ff:fe2c:141a 3e:c5:77:2c:14:1a stale                    1:55:21
              fe80::58e4:68ff:feb6:ccf7 5a:e4:68:b6:cc:f7 stale                    1:55:21
vlan30        10.1.30.3                 44:38:39:22:01:0c permanent      ext_learn 1:54:01
              10.1.30.4                 44:38:39:22:01:0d noarp          ext_learn 1:56:18
              10.1.30.5                 44:38:39:22:01:0e noarp          ext_learn 1:56:20
              10.1.30.103               2e:47:4b:40:ab:b4 reachable                1:54:00
              10.1.30.106               42:39:34:4c:a3:28 noarp          ext_learn 1:54:01
              fe80::2c47:4bff:fe40:abb4 2e:47:4b:40:ab:b4 reachable                1:55:21
              fe80::200:5eff:fe00:130   00:00:5e:00:01:30 reachable      router    1:53:15
              fe80::4039:34ff:fe4c:a328 42:39:34:4c:a3:28 noarp          ext_learn 1:55:21
              fe80::4638:39ff:fe22:10b  44:38:39:22:01:0b stale                    1:56:20
              fe80::4638:39ff:fe22:10c  44:38:39:22:01:0c permanent      ext_learn 1:54:01
              fe80::4638:39ff:fe22:10d  44:38:39:22:01:0d noarp          ext_learn 1:56:18
              fe80::4638:39ff:fe22:10e  44:38:39:22:01:0e noarp          ext_learn 1:56:20
vlan30-v0     10.1.30.103               2e:47:4b:40:ab:b4 stale                    1:54:01
              fe80::2c47:4bff:fe40:abb4 2e:47:4b:40:ab:b4 stale                    1:55:21
              fe80::4039:34ff:fe4c:a328 42:39:34:4c:a3:28 stale                    1:55:21
vlan4006_l3   10.0.1.34                 44:38:39:be:ef:34 noarp          ext_learn 1:54:01
              10.10.10.2                44:38:39:22:01:0c noarp          ext_learn 1:56:18
              10.10.10.3                44:38:39:22:01:0d noarp          ext_learn 1:56:18
              10.10.10.4                44:38:39:22:01:0e noarp          ext_learn 1:56:20
              fe80::4638:39ff:fe22:10c  44:38:39:22:01:0c permanent                1:56:16
vlan4063_l3   10.0.1.34                 44:38:39:be:ef:34 noarp          ext_learn 1:54:01
              10.10.10.2                44:38:39:22:01:0c noarp          ext_learn 1:56:18
              10.10.10.3                44:38:39:22:01:0d noarp          ext_learn 1:56:18
              10.10.10.4                44:38:39:22:01:0e noarp          ext_learn 1:56:20
              fe80::4638:39ff:fe22:10c  44:38:39:22:01:0c permanent                1:56:17
vxlan48       10.0.1.34                 44:38:39:be:ef:34 noarp          ext_learn 1:54:01
              10.10.10.2                44:38:39:22:01:0c noarp          ext_learn 1:56:18
              10.10.10.3                44:38:39:22:01:0d noarp          ext_learn 1:56:18
              10.10.10.4                44:38:39:22:01:0e noarp          ext_learn 1:56:20

```
Verify IPv4 routes are learned over L3VNI for inter-VLAN routed peers on VRFs RED and BLUE:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip route vrf RED'
Codes: K - kernel route, C - connected, L - local, S - static,
       R - RIP, O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       t - Table-Direct, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 01:57:47
C * 10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 01:57:38
C>* 10.1.10.0/24 is directly connected, vlan10, 01:57:38
L>* 10.1.10.1/32 is directly connected, vlan10-v0, 01:57:38
L>* 10.1.10.2/32 is directly connected, vlan10, 01:57:38
B>* 10.1.10.3/32 [20/0] via 10.10.10.2, vlan4063_l3 onlink, weight 1, 01:55:14
B>* 10.1.10.4/32 [20/0] via 10.10.10.3, vlan4063_l3 onlink, weight 1, 01:55:16
B>* 10.1.10.5/32 [20/0] via 10.10.10.4, vlan4063_l3 onlink, weight 1, 01:55:16
B>* 10.1.10.104/32 [20/0] via 10.0.1.34, vlan4063_l3 onlink, weight 1, 01:55:16
C * 10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 01:57:38
C>* 10.1.20.0/24 is directly connected, vlan20, 01:57:38
L>* 10.1.20.1/32 is directly connected, vlan20-v0, 01:57:38
L>* 10.1.20.2/32 is directly connected, vlan20, 01:57:38
B>* 10.1.20.3/32 [20/0] via 10.10.10.2, vlan4063_l3 onlink, weight 1, 01:55:14
B>* 10.1.20.4/32 [20/0] via 10.10.10.3, vlan4063_l3 onlink, weight 1, 01:55:16
B>* 10.1.20.5/32 [20/0] via 10.10.10.4, vlan4063_l3 onlink, weight 1, 01:55:16
B>* 10.1.20.105/32 [20/0] via 10.0.1.34, vlan4063_l3 onlink, weight 1, 01:55:16
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip route vrf BLUE'
Codes: K - kernel route, C - connected, L - local, S - static,
       R - RIP, O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       t - Table-Direct, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF BLUE:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 01:58:22
C * 10.1.30.0/24 [0/1024] is directly connected, vlan30-v0, 01:58:13
C>* 10.1.30.0/24 is directly connected, vlan30, 01:58:13
L>* 10.1.30.1/32 is directly connected, vlan30-v0, 01:58:13
L>* 10.1.30.2/32 is directly connected, vlan30, 01:58:13
B>* 10.1.30.3/32 [20/0] via 10.10.10.2, vlan4006_l3 onlink, weight 1, 01:55:49
B>* 10.1.30.4/32 [20/0] via 10.10.10.3, vlan4006_l3 onlink, weight 1, 01:55:51
B>* 10.1.30.5/32 [20/0] via 10.10.10.4, vlan4006_l3 onlink, weight 1, 01:55:51
B>* 10.1.30.106/32 [20/0] via 10.0.1.34, vlan4006_l3 onlink, weight 1, 01:55:51
```

Verify that the MAC address of the remote server is being populated into EVPN (only VNI 10 is shown for reference):

**Note:** The MAC addresses could be different in your simulation. Choose one of the remote MACs for the EVPN routes in the next command. In our example we used `44:38:39:22:01:0d`.

```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10 mac

LocMobSeq - local mobility sequence, RemMobSeq - remote mobility sequence,
RemoteVtep - Remote Vtep address, Esi - Remote Esi

MAC address        Type    LocMobSeq  RemMobSeq  Interface  RemoteVtep  Esi
-----------------  ------  ---------  ---------  ---------  ----------  ---
44:38:39:22:01:0b  local   0          0          vlan10
44:38:39:22:01:0c  local   1          0          peerlink
44:38:39:22:01:0d  remote  0          0                     10.0.1.34
44:38:39:22:01:0e  remote  0          0                     10.0.1.34
48:b0:2d:7c:93:5e  remote  0          0                     10.0.1.34
48:b0:2d:30:ed:1c  local   0          0          bond1
48:b0:2d:f5:ad:ca  remote  0          0                     10.0.1.34
48:b0:2d:fa:0a:d9  local   0          0          bond1
a2:f4:8a:29:3f:59  remote  1          0                     10.0.1.34
ca:cd:c4:55:6c:67  local   0          0          bond1

```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type 2' | grep 44:38:39:22:01:0d
 *> [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.20.4] RD 10.10.10.3:4
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.20.4] RD 10.10.10.3:4
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.20.4] RD 10.10.10.3:4
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.20.4] RD 10.10.10.3:4
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.20.4] RD 10.10.10.3:4
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *> [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:4
 *> [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.30.4] RD 10.10.10.3:5
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.30.4] RD 10.10.10.3:5
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.30.4] RD 10.10.10.3:5
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.30.4] RD 10.10.10.3:5
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.30.4] RD 10.10.10.3:5
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:22:01:0d
 *> [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:5
 *> [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.10.4] RD 10.10.10.3:6
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.10.4] RD 10.10.10.3:6
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.10.4] RD 10.10.10.3:6
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.10.4] RD 10.10.10.3:6
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[32]:[10.1.10.4] RD 10.10.10.3:6
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:22:01:0d
 *> [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d]:[128]:[fe80::4638:39ff:fe22:10d] RD 10.10.10.3:6
 *> [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:4
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:4
 *> [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:5
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:5
 *> [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:6
 *  [2]:[0]:[48]:[44:38:39:22:01:0d] RD 10.10.10.4:6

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
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.15.0 (Linux Kernel 5.15.079-1+cl5.15.0u25)"
```
You can examine all MIBs by running `snmpwalk` command:
```bash
ubuntu@oob-mgmt-server:~$ snmpwalk -v2c -c public 192.168.200.6 | head
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.15.0 (Linux Kernel 5.15.079-1+cl5.15.0u25)"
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
Check out all Cumulus-supported [MIBs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Supported-MIBs/).  

You can use MIB names instead of OIDs, which greatly improves the readability of the snmpd.conf file. You enable this by installing the `snmp-mibs-downloader`, which downloads SNMP MIBs to the switch before enabling traps. Check out the [MIB to OID Translation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP-Traps/#enable-mib-to-oid-translation) tool for more information.

### Syslog

Check that the switches send syslog messages to the syslog server (`oob-mgmt-server`):
```bash
ubuntu@oob-mgmt-server:~$ sudo cat /var/log/syslog | grep 192.168.200.6
Sep 21 11:03:35 oob-mgmt-server dhcpd[2581]: DHCPOFFER on 192.168.200.6 to 44:38:39:22:01:01 via eth1
Sep 21 11:03:35 oob-mgmt-server dhcpd[2581]: DHCPREQUEST for 192.168.200.6 (192.168.200.1) from 44:38:39:22:01:01 via eth1
Sep 21 11:03:35 oob-mgmt-server dhcpd[2581]: DHCPACK on 192.168.200.6 to 44:38:39:22:01:01 via eth1
...
```
Cumulus Linux sends logs through `rsyslog`, which writes them to files in the local `/var/log` directory. There are default rules in the `/etc/rsyslog.d/` directory such as `10-rules.conf`, `20-clagd.conf`, `22-linkstate.conf` and more. Check out [Syslog documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) for more information.
For Syslog server configuration, you can check out the [RSyslog official documentation](https://www.rsyslog.com/doc/master/).

<!-- AIR:page -->

## NetQ

[NetQ](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/) allows you to perform [monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/) and [validation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/) operations on your environment. You can monitor the physical layer, device inventory, underlay and overlay networks, validate services and protocols, and much more. 

In addition, you can leverage NetQ to [verify network connectivity](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Verify-Network-Connectivity/) using the powerful NetQ Trace feature. 

Both [NetQ CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-Command-Line-Overview/#) and [NetQ UI](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-User-Interface-Overview/) are available in this Air demo environment. So you can access the UI from the Air sidebar or use the NetQ CLI commands directly from the switches/servers. 

Below are a few NetQ CLI examples:
* Network services and protocols validation (e.g. EVPN, BGP, MLAG, NTP, etc.) 
* Network connectivity check using NetQ trace 
* Overlay network monitoring   

For more information, features and usage, check out the [NetQ CLI Reference](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/More-Documents/NetQ-CLI-Reference-Manual/).

Protocols and services validations:

**Note:** Depending on AIR platform usage, in some cases, you will see that NetQ agents are in a "rotten" state or have no information on the outputs below. If so, wait a few minutes to let NetQ get operational and collect all information and try again. 
**Note:** Netq commands can be run from the switches (leaf, spine, border) and servers, with the exception of oob-mgmt-server

```bash
cumulus@leaf01:mgmt:~$ netq check bgp
bgp check result summary:

Total nodes         : 10
Checked nodes       : 10
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Failed Sessions     : 0
Total Sessions      : 54


Session Establishment Test   : passed
Address Families Test        : passed
Router ID Test               : passed
Hold Time Test               : passed
Keep Alive Interval Test     : passed
Ipv4 Stale Path Time Test    : passed
Ipv6 Stale Path Time Test    : passed
Interface MTU Test           : passed
```
```bash
cumulus@leaf01:mgmt:~$ netq check mlag
mlag check result summary:

Total nodes         : 6
Checked nodes       : 6
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0


Peering Test             : passed
Backup IP Test           : passed
Clag SysMac Test         : passed
VXLAN Anycast IP Test    : passed
Bridge Membership Test   : passed
Spanning Tree Test       : passed
Dual Home Test           : passed
Single Home Test         : passed
Conflicted Bonds Test    : passed
ProtoDown Bonds Test     : passed
SVI Test                 : passed
```
Check all available NetQ validations using the `netq check <tab>` command:
```bash
cumulus@leaf01:mgmt:~$ netq check 
    addresses   :  IPv4/v6 addresses
    agents      :  Netq agent
    bgp         :  BGP info
    cl-version  :  Cumulus Linux version
    clag        :  Cumulus Multi-chassis LAG
    evpn        :  EVPN
    interfaces  :  network interface port
    mlag        :  Multi-chassis LAG (alias of clag)
    mtu         :  Link MTU
    ntp         :  NTP
    ospf        :  OSPF info
    roce        :  RoCE
    sensors     :  Temperature/Fan/PSU sensors
    vlan        :  VLAN
    vxlan       :  VxLAN
```
Network connectivity check (could take a few minutes):

**Note:** As the current NetQ AIR implementation doesn't support NetQ trace in VRF, we use the `default` VRF in this trace. In real deployment you can trace in VRF `RED` (`netq trace 10.1.20.105 from 10.1.10.101 vrf RED detail`).  

```bash
cumulus@leaf01:mgmt:~$ netq trace 10.1.20.105 from 10.1.10.101 vrf RED detail
Number of Paths: 8
Number of Paths with Errors: 0
Number of Paths with Warnings: 8
  Path: 1 Underlay mtu 9216 at leaf02:swp54 not enough encap headroom
  Path: 2 Underlay mtu 9216 at leaf02:swp53 not enough encap headroom
  Path: 3 Underlay mtu 9216 at leaf02:swp52 not enough encap headroom
  Path: 4 Underlay mtu 9216 at leaf02:swp51 not enough encap headroom
  Path: 5 Underlay mtu 9216 at leaf01:swp54 not enough encap headroom
  Path: 6 Underlay mtu 9216 at leaf01:swp53 not enough encap headroom
  Path: 7 Underlay mtu 9216 at leaf01:swp52 not enough encap headroom
  Path: 8 Underlay mtu 9216 at leaf01:swp51 not enough encap headroom
Path MTU: 9216

Id  Hop Hostname        InPort          InVlan InTunnel              InRtrIf         InVRF           OutRtrIf        OutVRF          OutTunnel             OutPort         OutVlan
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
1   1   server01                                                                                     uplink          default                               eth2
    2   leaf02          swp1            10                                                                                           vni: 20               swp54
    3   spine04         swp2                                         swp2            default         swp3            default                               swp3
    4   leaf03          swp54                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
2   1   server01                                                                                     uplink          default                               eth2
    2   leaf02          swp1            10                                                                                           vni: 20               swp53
    3   spine03         swp2                                         swp2            default         swp3            default                               swp3
    4   leaf03          swp53                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
3   1   server01                                                                                     uplink          default                               eth2
    2   leaf02          swp1            10                                                                                           vni: 20               swp52
    3   spine02         swp2                                         swp2            default         swp3            default                               swp3
    4   leaf03          swp52                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
4   1   server01                                                                                     uplink          default                               eth2
    2   leaf02          swp1            10                                                                                           vni: 20               swp51
    3   spine01         swp2                                         swp2            default         swp3            default                               swp3
    4   leaf03          swp51                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
5   1   server01                                                                                     uplink          default                               eth1
    2   leaf01          swp1            10                                                                                           vni: 20               swp54
    3   spine04         swp1                                         swp1            default         swp3            default                               swp3
    4   leaf03          swp54                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
6   1   server01                                                                                     uplink          default                               eth1
    2   leaf01          swp1            10                                                                                           vni: 20               swp53
    3   spine03         swp1                                         swp1            default         swp3            default                               swp3
    4   leaf03          swp53                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
7   1   server01                                                                                     uplink          default                               eth1
    2   leaf01          swp1            10                                                                                           vni: 20               swp52
    3   spine02         swp1                                         swp1            default         swp3            default                               swp3
    4   leaf03          swp52                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
8   1   server01                                                                                     uplink          default                               eth1
    2   leaf01          swp1            10                                                                                           vni: 20               swp51
    3   spine01         swp1                                         swp1            default         swp3            default                               swp3
    4   leaf03          swp51                  vni: 20                                                                                                     swp2            20
    5   server05        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
```
**Note:** The MTU warning `Underlay mtu 9216 at leaf02:swp54 not enough encap headroom` for all paths is to note that overlay jumbo packets won't pass in the network. 

Overlay network monitoring:
```bash
cumulus@leaf01:mgmt:~$ netq check vxlan
vxlan check result summary:

Total nodes         : 6
Checked nodes       : 6
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0


Vlan Consistency Test   : passed
BUM replication Test    : passed
```

```bash
cumulus@oob-mgmt-server:mgmt:~$ netq show vxlan

Matching vxlan records:
Hostname          VNI        Protocol     VTEP IP          VLAN   Replication List                    Last Changed
----------------- ---------- ------------ ---------------- ------ ----------------------------------- -------------------------
border01          4001       EVPN         10.0.1.255       4024                                       Wed Mar 22 10:03:04 2023
border01          4002       EVPN         10.0.1.255       4036                                       Wed Mar 22 10:03:04 2023
border02          4001       EVPN         10.0.1.255       4024                                       Wed Mar 22 10:02:56 2023
border02          4002       EVPN         10.0.1.255       4036                                       Wed Mar 22 10:02:56 2023
leaf01            4001       EVPN         10.0.1.12        4024                                       Wed Mar 22 10:03:13 2023
leaf01            4002       EVPN         10.0.1.12        4036                                       Wed Mar 22 10:03:13 2023
leaf01            10         EVPN         10.0.1.12        10     10.0.1.34(leaf04, leaf03)           Wed Mar 22 10:03:13 2023
leaf01            20         EVPN         10.0.1.12        20     10.0.1.34(leaf04, leaf03)           Wed Mar 22 10:03:13 2023
leaf01            30         EVPN         10.0.1.12        30     10.0.1.34(leaf04, leaf03)           Wed Mar 22 10:03:13 2023
leaf02            4001       EVPN         10.0.1.12        4024                                       Wed Mar 22 10:02:54 2023
leaf02            4002       EVPN         10.0.1.12        4036                                       Wed Mar 22 10:02:54 2023
leaf02            10         EVPN         10.0.1.12        10     10.0.1.34(leaf04, leaf03)           Wed Mar 22 10:02:54 2023
leaf02            20         EVPN         10.0.1.12        20     10.0.1.34(leaf04, leaf03)           Wed Mar 22 10:02:54 2023
leaf02            30         EVPN         10.0.1.12        30     10.0.1.34(leaf04, leaf03)           Wed Mar 22 10:02:54 2023
leaf03            4001       EVPN         10.0.1.34        4024                                       Wed Mar 22 10:03:13 2023
leaf03            4002       EVPN         10.0.1.34        4036                                       Wed Mar 22 10:03:13 2023
leaf03            10         EVPN         10.0.1.34        10     10.0.1.12(leaf02, leaf01)           Wed Mar 22 10:03:13 2023
leaf03            20         EVPN         10.0.1.34        20     10.0.1.12(leaf02, leaf01)           Wed Mar 22 10:03:13 2023
leaf03            30         EVPN         10.0.1.34        30     10.0.1.12(leaf02, leaf01)           Wed Mar 22 10:03:13 2023
leaf04            4001       EVPN         10.0.1.34        4024                                       Wed Mar 22 10:03:23 2023
leaf04            4002       EVPN         10.0.1.34        4036                                       Wed Mar 22 10:03:23 2023
leaf04            10         EVPN         10.0.1.34        10     10.0.1.12(leaf02, leaf01)           Wed Mar 22 10:03:23 2023
leaf04            20         EVPN         10.0.1.34        20     10.0.1.12(leaf02, leaf01)           Wed Mar 22 10:03:23 2023
leaf04            30         EVPN         10.0.1.34        30     10.0.1.12(leaf02, leaf01)           Wed Mar 22 10:03:23 2023
```

<!-- AIR:page -->


## Automation

In case you want to make configueration changes or re-apply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook (fully/specific roles) stored on the `oob-mgmt-server`. 

1. Login to the `oob-mgmt-server`
2. Enter to the `Cumulus-Linux-demo` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd Cumulus-Linux-demo/
```
3. Make sure you are on the `evpn_demo_nvue_5.x` branch:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git status | grep evpn_demo_nvue_5.x
On branch evpn_demo_nvue_5.x
Your branch is up to date with 'origin/evpn_demo_nvue_5.x'.
```
*In case you are on another branch, use the `git checkout` command to move the `evpn_demo_nvue_5.x` branch*
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git checkout evpn_demo_nvue_5.x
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
