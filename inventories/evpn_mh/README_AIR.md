<!-- AIR:tour -->

# Distributed EVPN Symmetric Routing With Multi-Homing

This environment demonstrates a best-practice configuration for deploying distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model. In this demo, we use the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) to set all-active server redundant environment with [EVPN Multihoming](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/) configuration to present EVPN fabric with **standardized L2 redundancy** on the ToR switches.

When using the symmetric model, each VTEP bridges and routes the traffic (ingress and egress). The layer 2 traffic is being bridged (VLAN-L2VNI) on the leaf ingress host port, then routed to special transit VNI which is used for all routed VXLAN traffic, called the L3VNI. All VXLAN traffic must be routed onto this L3VNI, tunneled across the layer 3 infrastructure, and routed off the L3VNI to the appropriate VLAN at the destination VTEP and ultimately bridged to the destination host.

In this model, the leaf switches only need to host the VLANs (mapped to VNIs) located on its rack and the L3VNI and its associated VLAN. This is because the ingress leaf switch doesn’t need to know the destination VNI. 

Multitenancy requires one L3VNI per VRF, and all switches participating in that VRF must be configured with the same L3VNI. The egress leaf uses the L3VNI to identify the VRF in which to route the packet.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.

EVPN Multihoming [EVPN-MH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/) is the standards-based replacement for [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) to provide L2 server redundancy on to the Top-of-Rack level.

When using EVPN-MH you get these benefits:
 * No peerlink (ISL) is needed between the ToR switches
 * More than two ToR can be used
 * Single BGP-EVPN control plane
 * Multi-vendor interoperability

With EVPN-MH ToR switches are divided into Ethernet Segments (ES). All segment peers synchronize their MAC database based on their unique ES-ID to forward traffic to the connected servers. 

Using the default Head-End-Replication (HER) method to replicate BUM (Broadcast, Unknown-Unicast and Multicast) overlay traffic in this deployment type is not optimal as there can be much more VTEPs than in other deployment types. So in EVPN-MH environments, we use [Protocol Independent Multicast Sparse Mode - PIM-SM](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Protocol-Independent-Multicast-PIM/) to handle the BUM traffic. To forward BUM traffic to remote VTEPs, L2 VNIs (VLANs) are added to a multicast group. Then, BUM traffic is forwarded to the group member VTEPs. That way, only the group members receive the traffic rather than all VTEPs on the HER list. Each L2 VNI (VLAN) should be set to a single multicast group for optimal underlay bandwidth utilization.

Check out [EVPN BUM Traffic with PIM-SM documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-PIM/) for more information and configuration examples.

## Features and Services

This demo includes the following features and services:

 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundancy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * [Graceful-Restart](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Border-Gateway-Protocol-BGP/Optional-BGP-Configuration/#graceful-bgp-restart)
 * [BFD](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Bidirectional-Forwarding-Detection-BFD/)
 * [PIM](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Protocol-Independent-Multicast-PIM/) to handle BUM traffic replication
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [EVPN-MH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/)
 * [Distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service

<!-- AIR:page -->

## Demo Topology Information 

### Devices

The topology consist of 10 switches running Cumulus Linux 5.10.0, 8 Ubuntu servers and 2 firewalls (Ubuntu).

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

**Note:** `border01` and `border02` have no downlinks configuration. They are preconfigured only with VXLAN L2/L3 VNIs, BPG IPv4 and EVPN AF on the uplinks, and PIM-SM configuration to connect the rest of the topology. `server07`, `server08`, `fw1`, and `fw2` are connected to the border leaves and have no configuration either. They exist in the topology for your convenience if you want to try other technologies and configurations related to this EVPN environment. E.g. [Prefix-based Routing (EVPN Type-5)](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#prefix-based-routing), custom fw apps to route between VRFs, services running on the servers, etc.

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
| border01    | eth0          | mgmt.   |          | 192.168.200.16/24 |
|             | lo            | default |          | 10.10.10.63/32    |
| border02    | eth0          | mgmt.   |          | 192.168.200.17/24 |
|             | lo            | default |          | 10.10.10.64/32    |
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
|           | swp51          | swp1            | spine01           |
|           | swp52          | swp1            | spine02           |
|           | swp53          | swp1            | spine03           |
|           | swp54          | swp1            | spine04           |
| leaf02    | swp1           | eth2(uplink)    | server01          |
|           | swp2           | eth2(uplink)    | server02          |
|           | swp3           | eth2(uplink)    | server03          |
|           | swp51          | swp2            | spine01           |
|           | swp52          | swp2            | spine02           |
|           | swp53          | swp2            | spine03           |
|           | swp54          | swp2            | spine04           |
| leaf03    | swp1           | eth1(uplink)    | server04          |
|           | swp2           | eth1(uplink)    | server05          |
|           | swp3           | eth1(uplink)    | server06          |
|           | swp51          | swp3            | spine01           |
|           | swp52          | swp3            | spine02           |
|           | swp53          | swp3            | spine03           |
|           | swp54          | swp3            | spine04           |
| leaf04    | swp1           | eth2(uplink)    | server04          |
|           | swp2           | eth2(uplink)    | server05          |
|           | swp3           | eth2(uplink)    | server06          |
|           | swp51          | swp4            | spine01           |
|           | swp52          | swp4            | spine02           |
|           | swp53          | swp4            | spine03           |
|           | swp54          | swp4            | spine04           |
| border01  | swp1           | eth1            | server07          |
|           | swp2           | eth1            | server08          |
|           | swp3           | eth1            | fw1               |
|           | swp4           | eth1            | fw2               |
|           | swp51          | swp5            | spine01           |
|           | swp52          | swp5            | spine02           |
|           | swp53          | swp5            | spine03           |
|           | swp54          | swp5            | spine04           |
| border02  | swp1           | eth2            | server07          |
|           | swp2           | eth2            | server08          |
|           | swp3           | eth2            | fw1               |
|           | swp4           | eth2            | fw2               |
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
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-200-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Tue Mar 14 13:27:27 UTC 2023

  System load:  0.15              Processes:             96
  Usage of /:   24.9% of 9.29GB   Users logged in:       0
  Memory usage: 43%               IP address for eth0:   192.168.200.10
  Swap usage:   0%                IP address for uplink: 10.1.10.101

 * Strictly confined Kubernetes makes edge and IoT secure. Learn how MicroK8s
   just raised the bar for easy, resilient and secure K8s cluster deployment.

   https://ubuntu.com/engage/secure-kubernetes-at-the-edge

13 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

New release '20.04.5 LTS' available.
Run 'do-release-upgrade' to upgrade to it.


*** System restart required ***
#########################################################
#      You are successfully logged in to: server01      #
#########################################################
Last login: Tue Mar 14 13:26:59 2023 from 192.168.200.1
```

Check `server04` reachability to validate L2 intra-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ ping 10.1.10.104 -c 3
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=2.62 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=1.61 ms
64 bytes from 10.1.10.104: icmp_seq=3 ttl=64 time=1.68 ms

--- 10.1.10.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.619/1.973/2.622/0.461 ms
```

Check `server02` and `server05` reachability to validate L3 inter-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ for srv in {20.102,20.105} ; do ping 10.1.${srv} -c 3; done
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=2.00 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=0.754 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=0.989 ms

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2031ms
rtt min/avg/max/mdev = 0.754/1.250/2.008/0.545 ms
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
64 bytes from 10.1.20.105: icmp_seq=1 ttl=62 time=2.95 ms
64 bytes from 10.1.20.105: icmp_seq=2 ttl=62 time=1.39 ms
64 bytes from 10.1.20.105: icmp_seq=3 ttl=62 time=1.64 ms

--- 10.1.20.105 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 1.393/1.997/2.957/0.686 ms
```

Check `server03` and `server06` reachability to ensure that L3 inter-VLAN connectivity is not allowed between VRFs:
```bash
ubuntu@server01:~$ for srv in {30.103,30.106} ; do ping 10.1.${srv} -c 3; done
PING 10.1.30.103 (10.1.30.103) 56(84) bytes of data.
From 10.1.10.3 icmp_seq=1 Destination Host Unreachable
From 10.1.10.3 icmp_seq=2 Destination Host Unreachable
From 10.1.10.3 icmp_seq=3 Destination Host Unreachable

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
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-200-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Tue Mar 14 13:29:01 UTC 2023

  System load:  0.02              Processes:             96
  Usage of /:   24.9% of 9.29GB   Users logged in:       0
  Memory usage: 43%               IP address for eth0:   192.168.200.12
  Swap usage:   0%                IP address for uplink: 10.1.30.103

 * Strictly confined Kubernetes makes edge and IoT secure. Learn how MicroK8s
   just raised the bar for easy, resilient and secure K8s cluster deployment.

   https://ubuntu.com/engage/secure-kubernetes-at-the-edge

13 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

New release '20.04.5 LTS' available.
Run 'do-release-upgrade' to upgrade to it.


*** System restart required ***
#########################################################
#      You are successfully logged in to: server03      #
#########################################################
Last login: Tue Mar 14 13:26:59 2023 from 192.168.200.1
```
```bash
ubuntu@server03:~$ ping 10.1.30.106 -c 3
PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
64 bytes from 10.1.30.106: icmp_seq=1 ttl=64 time=3.13 ms
64 bytes from 10.1.30.106: icmp_seq=2 ttl=64 time=1.91 ms
64 bytes from 10.1.30.106: icmp_seq=3 ttl=64 time=2.00 ms

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.918/2.350/3.133/0.557 ms
```
<!-- AIR:page -->

### Switches Configuration 

Although Cumulus Linux 5.10.0 uses NVUE `configuration` commands, still not all `show` commands were implemented. Thus, as for now, to verify switch configuration, present states and get information, you can use the old NCLU `show` commands. In future Cumulus releases, NCLU `show` commands will no longer be available and will be replaced with the new NVUE commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01` as a reference. The border leaves serve as the Multicast Rendezvous Points (RP), they have additional PIM configuration and will be presented on `border01`.

Login to `leaf01`:
```bash
ubuntu@oob-mgmt-server:$ ssh cumulus@leaf01
#####################################################################################
#  Welcome to NVIDIA Cumulus VX (TM) 5.10.0                                            #
#  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
#  for experiencing, testing and prototyping NVIDIA Cumulus' latest technology.     #
#  For any questions or technical support, visit our community site at:             #
#  https://www.nvidia.com/en-us/support                                             #
#####################################################################################
Linux leaf01 5.10.0-cl-1-amd64 #1 SMP Debian 5.10.079-1+cl5.10.0u25 (2023-08-04) x86_64
#####################################################################################
#                     You are successfully logged in to: leaf01                     #
#####################################################################################
Last login: Thu Sep 21 10:18:34 2023 from 192.168.200.1

cumulus@leaf01:mgmt:~$ nv config show
- header:
    model: VX
    nvue-api-version: nvue_v1
    rev-id: 1.0
    version: Cumulus Linux 5.10.0
- set:
    bridge:
      domain:
        br_default:
          type: vlan-aware
          vlan:
            '10':
              vni:
                '10':
                  flooding:
                    enable: on
                    multicast-group: 224.1.1.10
            '20':
              vni:
                '20':
                  flooding:
                    enable: on
                    multicast-group: 224.1.1.20
            '30':
              vni:
                '30':
                  flooding:
                    enable: on
                    multicast-group: 224.1.1.30
    evpn:
      enable: on
      multihoming:
        enable: on
        startup-delay: 10
      route-advertise:
        svi-ip: on
    interface:
      bond1:
        bond:
          member:
            swp1: {}
        bridge:
          domain:
            br_default:
              access: 10
        evpn:
          multihoming:
            segment:
              local-id: 1
      bond1-3:
        bond:
          lacp-bypass: on
          mode: lacp
        bridge:
          domain:
            br_default:
              stp:
                admin-edge: on
                auto-edge: on
                bpdu-guard: on
        evpn:
          multihoming:
            segment:
              df-preference: 50000
              enable: on
              mac-address: 44:38:39:BE:EF:AA
        link:
          mtu: 9216
        type: bond
      bond2:
        bond:
          member:
            swp2: {}
        bridge:
          domain:
            br_default:
              access: 20
        evpn:
          multihoming:
            segment:
              local-id: 2
      bond3:
        bond:
          member:
            swp3: {}
        bridge:
          domain:
            br_default:
              access: 30
        evpn:
          multihoming:
            segment:
              local-id: 3
      eth0:
        ip:
          address:
            192.168.200.6/24: {}
          vrf: mgmt
        type: eth
      lo:
        ip:
          address:
            10.10.10.1/32: {}
        router:
          pim:
            address-family:
              ipv4:
                use-source: 10.10.10.1
        type: loopback
      lo,swp51-54,vlan10,20,30:
        router:
          pim:
            enable: on
      swp51-54:
        evpn:
          multihoming:
            uplink: on
        link:
          state:
            up: {}
        type: swp
      vlan10:
        ip:
          address:
            10.1.10.2/24: {}
          vrr:
            address:
              10.1.10.1/24: {}
            mac-address: 00:00:00:00:00:10
        vlan: 10
      vlan10,20:
        ip:
          vrf: RED
      vlan10,20,30:
        ip:
          igmp:
            enable: on
          vrr:
            enable: on
            state:
              up: {}
        type: svi
      vlan20:
        ip:
          address:
            10.1.20.2/24: {}
          vrr:
            address:
              10.1.20.1/24: {}
            mac-address: 00:00:00:00:00:20
        vlan: 20
      vlan30:
        ip:
          address:
            10.1.30.2/24: {}
          vrf: BLUE
          vrr:
            address:
              10.1.30.1/24: {}
            mac-address: 00:00:00:00:00:30
        vlan: 30
    nve:
      vxlan:
        arp-nd-suppress: on
        enable: on
        source:
          address: 10.10.10.1
    router:
      bgp:
        enable: on
        graceful-restart:
          mode: helper-only
      pim:
        enable: on
        timers:
          keepalive: 3600
      vrr:
        enable: on
    service:
      dns:
        mgmt:
          server:
            1.1.1.1: {}
            8.8.8.8: {}
      ntp:
        mgmt:
          server:
            0.cumulusnetworks.pool.ntp.org:
              iburst: on
            1.cumulusnetworks.pool.ntp.org:
              iburst: on
            2.cumulusnetworks.pool.ntp.org:
              iburst: on
            3.cumulusnetworks.pool.ntp.org:
              iburst: on
      snmp-server:
        enable: on
        listening-address:
          all:
            vrf: mgmt
          all-v6:
            vrf: mgmt
        readonly-community:
          public:
            access:
              any: {}
      syslog:
        mgmt:
          server:
            192.168.200.1: {}
    system:
      global:
        anycast-mac: 44:38:39:BE:EF:AA
      hostname: leaf01
      message:
        post-login: |-
          #####################################################################################
          #                     You are successfully logged in to: leaf01                     #
          #####################################################################################
        pre-login: |-
          #####################################################################################
          #  Welcome to NVIDIA Cumulus VX (TM) 5.10.0                                            #
          #  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
          #  for experiencing, testing and prototyping NVIDIA Cumulus' latest technology.     #
          #  For any questions or technical support, visit our community site at:             #
          #  https://www.nvidia.com/en-us/support                                             #
          #####################################################################################
      timezone: Etc/UTC
    vrf:
      BLUE:
        evpn:
          enable: on
          vni:
            '4002': {}
        router:
          bgp:
            address-family:
              ipv4-unicast:
                enable: on
                redistribute:
                  connected:
                    enable: on
              l2vpn-evpn:
                enable: on
            autonomous-system: 65101
            enable: on
            router-id: 10.10.10.1
      RED:
        evpn:
          enable: on
          vni:
            '4001': {}
        router:
          bgp:
            address-family:
              ipv4-unicast:
                enable: on
                redistribute:
                  connected:
                    enable: on
              l2vpn-evpn:
                enable: on
            autonomous-system: 65101
            enable: on
            router-id: 10.10.10.1
      default:
        router:
          bgp:
            address-family:
              ipv4-unicast:
                enable: on
                redistribute:
                  connected:
                    enable: on
              l2vpn-evpn:
                enable: on
            autonomous-system: 65101
            enable: on
            neighbor:
              swp51:
                peer-group: underlay
                type: unnumbered
              swp52:
                peer-group: underlay
                type: unnumbered
              swp53:
                peer-group: underlay
                type: unnumbered
              swp54:
                peer-group: underlay
                type: unnumbered
            peer-group:
              underlay:
                address-family:
                  l2vpn-evpn:
                    enable: on
                bfd:
                  detect-multiplier: 3
                  enable: on
                  min-rx-interval: 300
                  min-tx-interval: 300
                remote-as: external
            router-id: 10.10.10.1
          pim:
            address-family:
              ipv4:
                rp:
                  10.10.100.100:
                    group-range:
                      224.1.1.0/24: {}
            ecmp:
              enable: on
            enable: on
      mgmt:
        router:
          static:
            0.0.0.0/0:
              address-family: ipv4-unicast
              via:
                192.168.200.1:
                  type: ipv4-address
```
Border leaf extra PIM RP configuration (and an additioanl loopback IP address for PIM):
```bash
          pim:
          ...
          ...
            msdp-mesh-group:
              rpmesh:
                member-address:
                  10.10.10.64: {}
                source-address: 10.10.10.63
...
...
      lo:
        ip:
          address:
            10.10.10.63/32: {}
            10.10.100.100/32: {}
```

You can also check the exact CLI commands set into the system by using the `nv config show -o commands` command:
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands
nv set bridge domain br_default type vlan-aware
nv set bridge domain br_default vlan 10 vni 10 flooding enable on
nv set bridge domain br_default vlan 10 vni 10 flooding multicast-group 224.1.1.10
nv set bridge domain br_default vlan 20 vni 20 flooding enable on
nv set bridge domain br_default vlan 20 vni 20 flooding multicast-group 224.1.1.20
nv set bridge domain br_default vlan 30 vni 30 flooding enable on
nv set bridge domain br_default vlan 30 vni 30 flooding multicast-group 224.1.1.30
nv set evpn enable on
nv set evpn multihoming enable on
nv set evpn multihoming startup-delay 10
nv set evpn route-advertise svi-ip on
nv set interface bond1 bond member swp1
nv set interface bond1 bridge domain br_default access 10
nv set interface bond1 evpn multihoming segment local-id 1
nv set interface bond1-3 bond lacp-bypass on
nv set interface bond1-3 bond mode lacp
nv set interface bond1-3 bridge domain br_default stp admin-edge on
nv set interface bond1-3 bridge domain br_default stp auto-edge on
nv set interface bond1-3 bridge domain br_default stp bpdu-guard on
nv set interface bond1-3 evpn multihoming segment df-preference 50000
nv set interface bond1-3 evpn multihoming segment enable on
nv set interface bond1-3 evpn multihoming segment mac-address 44:38:39:BE:EF:AA
nv set interface bond1-3 link mtu 9216
nv set interface bond1-3 type bond
nv set interface bond2 bond member swp2
nv set interface bond2 bridge domain br_default access 20
nv set interface bond2 evpn multihoming segment local-id 2
nv set interface bond3 bond member swp3
nv set interface bond3 bridge domain br_default access 30
nv set interface bond3 evpn multihoming segment local-id 3
nv set interface eth0 ip address 192.168.200.6/24
nv set interface eth0 ip vrf mgmt
nv set interface eth0 type eth
nv set interface lo ip address 10.10.10.1/32
nv set interface lo router pim address-family ipv4-unicast use-source 10.10.10.1
nv set interface lo type loopback
nv set interface lo,swp51-54,vlan10,20,30 router pim enable on
nv set interface swp51-54 evpn multihoming uplink on
nv set interface swp51-54 link state up
nv set interface swp51-54 type swp
nv set interface vlan10 ip address 10.1.10.2/24
nv set interface vlan10 ip vrr address 10.1.10.1/24
nv set interface vlan10 ip vrr mac-address 00:00:00:00:00:10
nv set interface vlan10 vlan 10
nv set interface vlan10,20 ip vrf RED
nv set interface vlan10,20,30 ip igmp enable on
nv set interface vlan10,20,30 ip vrr enable on
nv set interface vlan10,20,30 ip vrr state up
nv set interface vlan10,20,30 type svi
nv set interface vlan20 ip address 10.1.20.2/24
nv set interface vlan20 ip vrr address 10.1.20.1/24
nv set interface vlan20 ip vrr mac-address 00:00:00:00:00:20
nv set interface vlan20 vlan 20
nv set interface vlan30 ip address 10.1.30.2/24
nv set interface vlan30 ip vrf BLUE
nv set interface vlan30 ip vrr address 10.1.30.1/24
nv set interface vlan30 ip vrr mac-address 00:00:00:00:00:30
nv set interface vlan30 vlan 30
nv set nve vxlan arp-nd-suppress on
nv set nve vxlan enable on
nv set nve vxlan source address 10.10.10.1
nv set router bgp enable on
nv set router bgp graceful-restart mode helper-only
nv set router pim enable on
nv set router pim timers keepalive 3600
nv set router vrr enable on
nv set service dns mgmt server 1.1.1.1
nv set service dns mgmt server 8.8.8.8
nv set service ntp mgmt server 0.cumulusnetworks.pool.ntp.org iburst on
nv set service ntp mgmt server 1.cumulusnetworks.pool.ntp.org iburst on
nv set service ntp mgmt server 2.cumulusnetworks.pool.ntp.org iburst on
nv set service ntp mgmt server 3.cumulusnetworks.pool.ntp.org iburst on
nv set service snmp-server enable on
nv set service snmp-server listening-address all vrf mgmt
nv set service snmp-server listening-address all-v6 vrf mgmt
nv set service snmp-server readonly-community public access any
nv set service syslog mgmt server 192.168.200.1
nv set system global anycast-mac 44:38:39:BE:EF:AA
nv set system hostname leaf01
nv set system message post-login '#####################################################################################
#                     You are successfully logged in to: leaf01                     #
#####################################################################################'
nv set system message pre-login '#####################################################################################
#  Welcome to NVIDIA Cumulus VX (TM) 5.10.0                                            #
#  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
#  for experiencing, testing and prototyping NVIDIA Cumulus'"'"' latest technology.     #
#  For any questions or technical support, visit our community site at:             #
#  https://www.nvidia.com/en-us/support                                             #
#####################################################################################'
nv set system timezone Etc/UTC
nv set vrf BLUE evpn enable on
nv set vrf BLUE evpn vni 4002
nv set vrf BLUE router bgp address-family ipv4-unicast enable on
nv set vrf BLUE router bgp address-family ipv4-unicast redistribute connected enable on
nv set vrf BLUE router bgp address-family l2vpn-evpn enable on
nv set vrf BLUE router bgp autonomous-system 65101
nv set vrf BLUE router bgp enable on
nv set vrf BLUE router bgp router-id 10.10.10.1
nv set vrf RED evpn enable on
nv set vrf RED evpn vni 4001
nv set vrf RED router bgp address-family ipv4-unicast enable on
nv set vrf RED router bgp address-family ipv4-unicast redistribute connected enable on
nv set vrf RED router bgp address-family l2vpn-evpn enable on
nv set vrf RED router bgp autonomous-system 65101
nv set vrf RED router bgp enable on
nv set vrf RED router bgp router-id 10.10.10.1
nv set vrf default router bgp address-family ipv4-unicast enable on
nv set vrf default router bgp address-family ipv4-unicast redistribute connected enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp autonomous-system 65101
nv set vrf default router bgp enable on
nv set vrf default router bgp neighbor swp51 peer-group underlay
nv set vrf default router bgp neighbor swp51 type unnumbered
nv set vrf default router bgp neighbor swp52 peer-group underlay
nv set vrf default router bgp neighbor swp52 type unnumbered
nv set vrf default router bgp neighbor swp53 peer-group underlay
nv set vrf default router bgp neighbor swp53 type unnumbered
nv set vrf default router bgp neighbor swp54 peer-group underlay
nv set vrf default router bgp neighbor swp54 type unnumbered
nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
nv set vrf default router bgp peer-group underlay bfd detect-multiplier 3
nv set vrf default router bgp peer-group underlay bfd enable on
nv set vrf default router bgp peer-group underlay bfd min-rx-interval 300
nv set vrf default router bgp peer-group underlay bfd min-tx-interval 300
nv set vrf default router bgp peer-group underlay remote-as external
nv set vrf default router bgp router-id 10.10.10.1
nv set vrf default router pim address-family ipv4 rp 10.10.100.100 group-range 224.1.1.0/24
nv set vrf default router pim ecmp enable on
nv set vrf default router pim enable on
nv set vrf mgmt router static 0.0.0.0/0 address-family ipv4-unicast
nv set vrf mgmt router static 0.0.0.0/0 via 192.168.200.1 type ipv4-address
```

```bash
cumulus@border01:mgmt:~$ nv config show -o commands
...
nv set vrf default router pim msdp-mesh-group rpmesh member-address 10.10.10.64
nv set vrf default router pim msdp-mesh-group rpmesh source-address 10.10.10.63
...
nv set interface lo ip address 10.10.100.100/32
```

To view the startup-configuration, you can print the `startup.yaml` file by `cat /etc/nvue.d/startup.yaml`.

**Note:** NVUE is a declarative CLI that allows you to handle switch configuration as a regular Git repository. It uses a Git-based configuration engine to enable commit, revert, branch, stash and diff behaviors. Check out the [Configuration Management Commands](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/#configuration-management-commands) for more information.

<!-- AIR:page -->

### Protocols State

Verify bridge `br_default` is configured correctly:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default
                 operational  applied
---------------  -----------  ----------
ageing           1800         1800
encap            802.1Q       802.1Q
mac-address                   auto
type             vlan-aware   vlan-aware
untagged         1            1
vlan-vni-offset               0
multicast
  snooping
    enable       off          off
    querier
      enable     off
stp
  mode           rstp         rstp
  priority       32768        32768
  state          up           up
  [vlan]         0
  [counters]     bond1
  [counters]     bond2
  [counters]     bond3
  [counters]     vxlan48
  [port]         bond1
  [port]         bond2
  [port]         bond3
  [port]         vxlan48
[vlan]           10           10
[vlan]           20           20
[vlan]           30           30
[mdb]
[port]           bond1
[port]           bond2
[port]           bond3
[port]           vxlan48
[router-port]    1
```

#### Ethernet Segments 

Verify bonds operational state:
```bash
cumulus@leaf01:mgmt:~$ nv show interface | grep bond
bond1       up     1G     9216   bond
bond2       up     1G     9216   bond
bond3       up     1G     9216   bond 
```
Verfify EVPN-MH is operational, and MH uplinks are set and active:
```bash
cumulus@leaf01:mgmt:~$ nv show evpn multihoming
                     operational  applied
-------------------  -----------  -------
enable                            on
mac-holdtime         1080         1080
neighbor-holdtime    1080         1080
startup-delay        10           10
ead-evi-route
  rx                              on
  tx                              on
segment
  df-preference                   32767
startup-delay-timer  --:--:--
uplink-active        4
uplink-count         4
```
Verify ESI (Ethernet Segment ID) assignment on the bonds:

```bash
cumulus@leaf01:mgmt:~$ nv show int bond1 evpn multihoming
                 operational  applied
---------------  -----------  -----------------
uplink                        off
segment
  enable                      on
  df-preference               50000
  local-id                    1
  mac-address                 44:38:39:BE:EF:AA
cumulus@leaf01:mgmt:~$ nv show int bond2 evpn multihoming
                 operational  applied
---------------  -----------  -----------------
uplink                        off
segment
  enable                      on
  df-preference               50000
  local-id                    2
  mac-address                 44:38:39:BE:EF:AA
cumulus@leaf01:mgmt:~$ nv show int bond3 evpn multihoming
                 operational  applied
---------------  -----------  -----------------
uplink                        off
segment
  enable                      on
  df-preference               50000
  local-id                    3
  mac-address                 44:38:39:BE:EF:AA
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn multihoming esi
ESInterface - Local interface, NHG - Nexthop group ID, DFPref - Designated
forwarder preference, VNICnt - ESI EVPN instances, MacCnt - Mac entries using
this ES as destination, RemoteVTEPs - Remote tunnel Endpoint

ESI                            ESInterface  NHG        DFPref  VNICnt  MacCnt  Flags                 RemoteVTEPs
-----------------------------  -----------  ---------  ------  ------  ------  --------------------  -----------
03:44:38:39:be:ef:aa:00:00:01  bond1        5.369e+08  50000   1       3       bridge-port           10.10.10.2
03:44:38:39:be:ef:aa:00:00:02  bond2        5.369e+08  50000   1       3       bridge-port           10.10.10.2
03:44:38:39:be:ef:aa:00:00:03  bond3        5.369e+08  50000   1       3       bridge-port           10.10.10.2
03:44:38:39:be:ef:bb:00:00:01               5.369e+08  0       0       3       nexthop-group-active  10.10.10.3
                                                                                                     10.10.10.4
03:44:38:39:be:ef:bb:00:00:02               5.369e+08  0       0       3       nexthop-group-active  10.10.10.3
                                                                                                     10.10.10.4
03:44:38:39:be:ef:bb:00:00:03               5.369e+08  0       0       3       nexthop-group-active  10.10.10.3
                                                                                                     10.10.10.4
```
Verfify local VNI to ESI mapping:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show evpn es-evi'
Type: L local, R remote
VNI      ESI                            Type
10       03:44:38:39:be:ef:aa:00:00:01  L
30       03:44:38:39:be:ef:aa:00:00:03  L
20       03:44:38:39:be:ef:aa:00:00:02  L
```
Verfify ES per VNI information learned via EVPN type-1 and type-4 routes:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn es-evi'
Flags: L local, R remote, I inconsistent
VTEP-Flags: E EAD-per-ES, V EAD-per-EVI
VNI      ESI                            Flags VTEPs
20       03:44:38:39:be:ef:aa:00:00:02  LR    10.10.10.2(EV)
20       03:44:38:39:be:ef:bb:00:00:02  R     10.10.10.3(EV),10.10.10.4(EV)
30       03:44:38:39:be:ef:aa:00:00:03  LR    10.10.10.2(EV)
30       03:44:38:39:be:ef:bb:00:00:03  R     10.10.10.3(EV),10.10.10.4(EV)
10       03:44:38:39:be:ef:aa:00:00:01  LR    10.10.10.2(EV)
10       03:44:38:39:be:ef:bb:00:00:01  R     10.10.10.3(EV),10.10.10.4(EV)
```
Verfify ESI to VRF information:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn es-vrf'
ES-VRF Flags: A Active
ESI                            VRF             Flags IPv4-NHG IPv6-NHG Ref
03:44:38:39:be:ef:aa:00:00:01  VRF RED         A     70312505 70312506 1
03:44:38:39:be:ef:aa:00:00:02  VRF RED         A     70312503 70312504 1
03:44:38:39:be:ef:aa:00:00:03  VRF BLUE        A     70312501 70312502 1
03:44:38:39:be:ef:bb:00:00:01  VRF RED         A     70312507 70312508 1
03:44:38:39:be:ef:bb:00:00:02  VRF RED         A     70312511 70312512 1
03:44:38:39:be:ef:bb:00:00:03  VRF BLUE        A     70312509 70312510 1
cumulus@leaf01:mgmt:~$
```
Verify EVPN type-1 and type-4 routes learned:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type ead'
BGP table version is 29, local router ID is 10.10.10.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
EVPN type-1 prefix: [1]:[EthTag]:[ESI]:[IPlen]:[VTEP-IP]:[Frag-id]
EVPN type-2 prefix: [2]:[EthTag]:[MAClen]:[MAC]:[IPlen]:[IP]
EVPN type-3 prefix: [3]:[EthTag]:[IPlen]:[OrigIP]
EVPN type-4 prefix: [4]:[ESI]:[IPlen]:[OrigIP]
EVPN type-5 prefix: [5]:[EthTag]:[IPlen]:[IP]

   Network          Next Hop            Metric LocPrf Weight Path
                    Extended Community
Route Distinguisher: 10.10.10.1:2
*> [1]:[0]:[03:44:38:39:be:ef:aa:00:00:02]:[128]:[::]:[0] RD 10.10.10.1:2
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 RT:65101:20
Route Distinguisher: 10.10.10.1:3
*> [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:01]:[128]:[::]:[0] RD 10.10.10.1:3
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 ESI-label-Rt:AA RT:65101:10
Route Distinguisher: 10.10.10.1:4
*> [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:02]:[128]:[::]:[0] RD 10.10.10.1:4
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 ESI-label-Rt:AA RT:65101:20
Route Distinguisher: 10.10.10.1:5
*> [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:03]:[128]:[::]:[0] RD 10.10.10.1:5
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 ESI-label-Rt:AA RT:65101:30
Route Distinguisher: 10.10.10.1:8
*> [1]:[0]:[03:44:38:39:be:ef:aa:00:00:03]:[128]:[::]:[0] RD 10.10.10.1:8
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 RT:65101:30
Route Distinguisher: 10.10.10.1:9
*> [1]:[0]:[03:44:38:39:be:ef:aa:00:00:01]:[128]:[::]:[0] RD 10.10.10.1:9
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 RT:65101:10
Route Distinguisher: 10.10.10.2:3
*> [1]:[0]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:3
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:3
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:3
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:3
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8
Route Distinguisher: 10.10.10.2:4
*> [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:4
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:4
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:4
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:4
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.2:5
*> [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:5
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:5
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:5
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:5
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    RT:65102:20 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.2:7
*> [1]:[0]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:7
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:7
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:7
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:7
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8
Route Distinguisher: 10.10.10.2:8
*> [1]:[0]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:8
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:8
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:8
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:8
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    RT:65102:10 ET:8
Route Distinguisher: 10.10.10.2:9
*> [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:9
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:9
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:9
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.2:9
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    RT:65102:30 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.3:4
*> [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:4
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:4
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:4
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:4
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8
Route Distinguisher: 10.10.10.3:5
*> [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:5
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:5
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:5
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:5
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.3:6
*> [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:6
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:6
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:6
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:6
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8
Route Distinguisher: 10.10.10.3:7
*> [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:7
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:7
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:7
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:7
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    RT:65103:10 ET:8
Route Distinguisher: 10.10.10.3:8
*> [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:8
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:8
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:8
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:8
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    RT:65103:20 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.3:9
*> [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:9
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:9
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:9
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.3:9
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    RT:65103:30 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.4:2
*> [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:2
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:2
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:2
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:2
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8
Route Distinguisher: 10.10.10.4:3
*> [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:3
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:3
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:3
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:3
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.4:4
*> [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:4
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:4
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:4
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:4
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    RT:65104:20 ET:8 ESI-label-Rt:AA
Route Distinguisher: 10.10.10.4:7
*> [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:7
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:7
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:7
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:7
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8
Route Distinguisher: 10.10.10.4:8
*> [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:8
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:8
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:8
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8
*  [1]:[0]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:8
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    RT:65104:10 ET:8
Route Distinguisher: 10.10.10.4:9
*> [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:9
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:9
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:9
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8 ESI-label-Rt:AA
*  [1]:[4294967295]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[0.0.0.0]:[0] RD 10.10.10.4:9
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    RT:65104:30 ET:8 ESI-label-Rt:AA

Displayed 24 prefixes (78 paths) (of requested type)
cumulus@leaf01:mgmt:~$

```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type es'
BGP table version is 2, local router ID is 10.10.10.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
EVPN type-1 prefix: [1]:[EthTag]:[ESI]:[IPlen]:[VTEP-IP]:[Frag-id]
EVPN type-2 prefix: [2]:[EthTag]:[MAClen]:[MAC]:[IPlen]:[IP]
EVPN type-3 prefix: [3]:[EthTag]:[IPlen]:[OrigIP]
EVPN type-4 prefix: [4]:[ESI]:[IPlen]:[OrigIP]
EVPN type-5 prefix: [5]:[EthTag]:[IPlen]:[IP]

   Network          Next Hop            Metric LocPrf Weight Path
                    Extended Community
Route Distinguisher: 10.10.10.1:3
*> [4]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[10.10.10.1] RD 10.10.10.1:3
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 50000)
Route Distinguisher: 10.10.10.1:4
*> [4]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[10.10.10.1] RD 10.10.10.1:4
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 50000)
Route Distinguisher: 10.10.10.1:5
*> [4]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[10.10.10.1] RD 10.10.10.1:5
                    10.10.10.1 (leaf01)
                                                       32768 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 50000)
Route Distinguisher: 10.10.10.2:4
*> [4]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[10.10.10.2] RD 10.10.10.2:4
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[10.10.10.2] RD 10.10.10.2:4
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[10.10.10.2] RD 10.10.10.2:4
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:01]:[32]:[10.10.10.2] RD 10.10.10.2:4
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
Route Distinguisher: 10.10.10.2:5
*> [4]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[10.10.10.2] RD 10.10.10.2:5
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[10.10.10.2] RD 10.10.10.2:5
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[10.10.10.2] RD 10.10.10.2:5
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:02]:[32]:[10.10.10.2] RD 10.10.10.2:5
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
Route Distinguisher: 10.10.10.2:9
*> [4]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[10.10.10.2] RD 10.10.10.2:9
                    10.10.10.2 (spine01)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[10.10.10.2] RD 10.10.10.2:9
                    10.10.10.2 (spine02)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[10.10.10.2] RD 10.10.10.2:9
                    10.10.10.2 (spine03)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:aa:00:00:03]:[32]:[10.10.10.2] RD 10.10.10.2:9
                    10.10.10.2 (spine04)
                                                           0 65100 65102 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:aa DF: (alg: 2, pref: 32767)
Route Distinguisher: 10.10.10.3:5
*> [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.3] RD 10.10.10.3:5
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.3] RD 10.10.10.3:5
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.3] RD 10.10.10.3:5
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.3] RD 10.10.10.3:5
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
Route Distinguisher: 10.10.10.3:8
*> [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.3] RD 10.10.10.3:8
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.3] RD 10.10.10.3:8
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.3] RD 10.10.10.3:8
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.3] RD 10.10.10.3:8
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
Route Distinguisher: 10.10.10.3:9
*> [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.3] RD 10.10.10.3:9
                    10.10.10.3 (spine01)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.3] RD 10.10.10.3:9
                    10.10.10.3 (spine02)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.3] RD 10.10.10.3:9
                    10.10.10.3 (spine03)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
*  [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.3] RD 10.10.10.3:9
                    10.10.10.3 (spine04)
                                                           0 65100 65103 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 50000)
Route Distinguisher: 10.10.10.4:3
*> [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.4] RD 10.10.10.4:3
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.4] RD 10.10.10.4:3
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.4] RD 10.10.10.4:3
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:01]:[32]:[10.10.10.4] RD 10.10.10.4:3
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
Route Distinguisher: 10.10.10.4:4
*> [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.4] RD 10.10.10.4:4
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.4] RD 10.10.10.4:4
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.4] RD 10.10.10.4:4
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:02]:[32]:[10.10.10.4] RD 10.10.10.4:4
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
Route Distinguisher: 10.10.10.4:9
*> [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.4] RD 10.10.10.4:9
                    10.10.10.4 (spine01)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.4] RD 10.10.10.4:9
                    10.10.10.4 (spine02)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.4] RD 10.10.10.4:9
                    10.10.10.4 (spine03)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)
*  [4]:[03:44:38:39:be:ef:bb:00:00:03]:[32]:[10.10.10.4] RD 10.10.10.4:9
                    10.10.10.4 (spine04)
                                                           0 65100 65104 i
                    ET:8 ES-Import-Rt:44:38:39:be:ef:bb DF: (alg: 2, pref: 32767)

Displayed 12 prefixes (39 paths) (of requested type)
cumulus@leaf01:mgmt:~$
```
<!-- AIR:page -->

#### PIM

Verify PIM state:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip pim state'
Codes: J -> Pim Join, I -> IGMP Report, S -> Source, * -> Inherited from (*,G), V -> VxLAN, M -> Muted
Active Source           Group            RPT  IIF               OIL
1      *                224.1.1.10       y    swp54             pimreg(I    ), ipmr-lo(     )
1      10.10.10.1       224.1.1.10       n    lo                ipmr-lo(   *M), swp53( J   ), swp52( J   ), swp51( J   )
1      10.10.10.2       224.1.1.10       n    swp53             ipmr-lo(   * )
1      10.10.10.3       224.1.1.10       n    swp51             ipmr-lo(   * )
1      10.10.10.4       224.1.1.10       n    swp53             ipmr-lo(   * )
1      *                224.1.1.20       y    swp53             pimreg(I    ), ipmr-lo(     )
1      10.10.10.1       224.1.1.20       n    lo                ipmr-lo(   *M), swp53( J   ), swp52( J   ), swp54( J   )
1      10.10.10.2       224.1.1.20       n    swp51             ipmr-lo(   * )
1      10.10.10.3       224.1.1.20       n    swp51             ipmr-lo(   * )
1      10.10.10.4       224.1.1.20       n    swp54             ipmr-lo(   * )
1      *                224.1.1.30       y    swp52             pimreg(I    ), ipmr-lo(     )
1      10.10.10.1       224.1.1.30       n    lo                ipmr-lo(   *M), swp53( J   ), swp52( J   ), swp51( J   )
1      10.10.10.2       224.1.1.30       n    swp51             ipmr-lo(   * )
1      10.10.10.3       224.1.1.30       n    swp54             ipmr-lo(   * )
1      10.10.10.4       224.1.1.30       n    swp51             ipmr-lo(   * )

```
Verify PIM multicast routing table:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip mroute'
IP Multicast Routing Table
Flags: S - Sparse, C - Connected, P - Pruned
       R - SGRpt Pruned, F - Register flag, T - SPT-bit set
 Source      Group       Flags  Proto  Input  Output   TTL  Uptime
 *           224.1.1.10  S      IGMP   swp54  pimreg   1    1250:18:1
                                              ipmr-lo  1
 10.10.10.1  224.1.1.10  SFT    PIM    lo     swp53    1    1250:18:1
                                PIM           swp52    1
                                PIM           swp51    1
 10.10.10.2  224.1.1.10  ST     STAR   swp53  ipmr-lo  1    1250:17:4
 10.10.10.3  224.1.1.10  ST     STAR   swp51  ipmr-lo  1    1250:17:5
 10.10.10.4  224.1.1.10  ST     STAR   swp53  ipmr-lo  1    1250:17:4
 *           224.1.1.20  S      IGMP   swp53  pimreg   1    1250:18:1
                                              ipmr-lo  1
 10.10.10.1  224.1.1.20  SFT    PIM    lo     swp53    1    1250:18:1
                                PIM           swp52    1
                                PIM           swp54    1
 10.10.10.2  224.1.1.20  ST     STAR   swp51  ipmr-lo  1    1250:17:4
 10.10.10.3  224.1.1.20  ST     STAR   swp51  ipmr-lo  1    1250:18:0
 10.10.10.4  224.1.1.20  ST     STAR   swp54  ipmr-lo  1    1250:17:4
 *           224.1.1.30  S      IGMP   swp52  pimreg   1    1250:18:1
                                              ipmr-lo  1
 10.10.10.1  224.1.1.30  SFT    PIM    lo     swp53    1    1250:18:1
                                PIM           swp52    1
                                PIM           swp51    1
 10.10.10.2  224.1.1.30  ST     STAR   swp51  ipmr-lo  1    1250:17:4
 10.10.10.3  224.1.1.30  ST     STAR   swp54  ipmr-lo  1    1250:17:4
 10.10.10.4  224.1.1.30  ST     STAR   swp51  ipmr-lo  1    1250:17:4

cumulus@leaf01:mgmt:~$
```
Verify all PIM interfaces:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip pim interface'
 Interface  State  Address     PIM Nbrs  PIM DR        FHR  IfChannels
 ipmr-lo    up     10.10.10.1  0         local         0    3
 lo         up     10.10.10.1  0         local         0    0
 pimreg     up     0.0.0.0     0         local         0    0
 swp51      up     10.10.10.1  1         10.10.10.101  0    2
 swp52      up     10.10.10.1  1         10.10.10.102  0    3
 swp53      up     10.10.10.1  1         10.10.10.103  0    3
 swp54      up     10.10.10.1  1         10.10.10.104  0    1
```
Check the active multicast source interface on the switch:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip pim upstream'
 Iif    Source      Group       State   Uptime     JoinTimer  RSTimer   KATimer   RefCnt
 swp54  *           224.1.1.10  J       1250:19:3  00:00:25   --:--:--  --:--:--  2
 lo     10.10.10.1  224.1.1.10  J,RegP  1250:19:4  --:--:--   00:00:59  00:59:38  5
 swp53  10.10.10.2  224.1.1.10  J       1250:19:1  00:00:25   --:--:--  00:59:42  1
 swp51  10.10.10.3  224.1.1.10  J       01:44:31   00:00:25   --:--:--  00:59:45  1
 swp53  10.10.10.4  224.1.1.10  J       1250:19:1  00:00:25   --:--:--  00:59:39  1
 swp53  *           224.1.1.20  J       1250:19:3  00:00:25   --:--:--  --:--:--  2
 lo     10.10.10.1  224.1.1.20  J,RegP  1250:19:4  --:--:--   00:01:03  00:59:42  5
 swp51  10.10.10.2  224.1.1.20  J       1250:19:1  00:00:25   --:--:--  00:59:43  1
 swp51  10.10.10.3  224.1.1.20  J       01:44:31   00:00:25   --:--:--  00:59:45  1
 swp54  10.10.10.4  224.1.1.20  J       1250:19:1  00:00:25   --:--:--  00:59:45  1
 swp52  *           224.1.1.30  J       1250:19:3  00:00:25   --:--:--  --:--:--  2
 lo     10.10.10.1  224.1.1.30  J,RegP  1250:19:4  --:--:--   00:00:10  00:59:38  6
 swp51  10.10.10.2  224.1.1.30  J       1250:19:1  00:00:25   --:--:--  00:59:43  1
 swp54  10.10.10.3  224.1.1.30  J       01:44:31   00:00:25   --:--:--  00:59:51  1
 swp51  10.10.10.4  224.1.1.30  J       1250:19:1  00:00:25   --:--:--  00:59:35  1
``` 
Check PIM next hops using the `show ip pim nexthop` command in `vtysh` mode:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c "show ip pim nexthop"
Number of registered addresses: 4
Address         Interface        Nexthop
---------------------------------------------
10.10.10.3      swp52            10.10.10.102
10.10.10.3      swp53            10.10.10.103
10.10.10.3      swp51            10.10.10.101
10.10.10.3      swp54            10.10.10.104
10.10.100.100   swp52            10.10.10.102
10.10.100.100   swp53            10.10.10.103
10.10.100.100   swp51            10.10.10.101
10.10.100.100   swp54            10.10.10.104
10.10.10.4      swp52            10.10.10.102
10.10.10.4      swp53            10.10.10.103
10.10.10.4      swp51            10.10.10.101
10.10.10.4      swp54            10.10.10.104
10.10.10.2      swp52            10.10.10.102
10.10.10.2      swp53            10.10.10.103
10.10.10.2      swp51            10.10.10.101
10.10.10.2      swp54            10.10.10.104
```

Verify the MSDP session state on the RP (border leaves):
```bash
cumulus@border01:mgmt:~$ sudo vtysh -c 'sh ip msdp mesh-group'
Mesh group : rpmesh
  Source : 10.10.10.63
  Member                 State
  10.10.10.64      established
```
Verify only the border leaves are set as PIM RP:
```bash
cumulus@border01:mgmt:~$ sudo vtysh -c 'sh ip pim rp-info'
 RP address     group/prefix-list  OIF  I am RP  Source  Group-Type
 10.10.100.100  224.1.1.0/24       lo   yes      Static  ASM
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'sh ip pim rp-info'
 RP address     group/prefix-list  OIF    I am RP  Source  Group-Type
 10.10.100.100  224.1.1.0/24       swp52  no       Static  ASM

```

For more information about PIM, show commands and troubleshooting, check out PIM [documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Protocol-Independent-Multicast-PIM/#troubleshooting).

<!-- AIR:page -->

#### VXLAN and BGP-EVPN

Verify NVE interface (VTEP) state and configuration:
```bash
cumulus@leaf01:mgmt:~$ nv show nve vxlan
                          operational  applied
------------------------  -----------  ----------
enable                    on           on
arp-nd-suppress           on           on
mac-learning              off          off
mtu                       9216         9216
port                      4789         4789
decapsulation
  dscp
    action                derive       derive
encapsulation
  dscp
    action                derive       derive
flooding
  enable                  on           on
  [head-end-replication]  evpn         evpn
mlag
  shared-address          none         none
source
  address                 10.10.10.1   10.10.10.1
```

Verify BGP peerings (IPv4 and EVPN AF):
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp sum'

IPv4 Unicast Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 15
RIB entries 21, using 4032 bytes of memory
Peers 4, using 79 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
spine01(swp51)  4      65100      2355      2363        0    0    0 01:50:11            7       11 N/A
spine02(swp52)  4      65100      2389      2363        0    0    0 01:50:11            7       11 N/A
spine03(swp53)  4      65100      2355      2363        0    0    0 01:50:11            7       11 N/A
spine04(swp54)  4      65100      2374      2363        0    0    0 01:50:11            7       11 N/A

Total number of neighbors 4

L2VPN EVPN Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 0
RIB entries 47, using 9024 bytes of memory
Peers 4, using 79 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
spine01(swp51)  4      65100      2355      2363        0    0    0 01:50:11           87      117 N/A
spine02(swp52)  4      65100      2389      2363        0    0    0 01:50:11           87      117 N/A
spine03(swp53)  4      65100      2355      2363        0    0    0 01:50:11           87      117 N/A
spine04(swp54)  4      65100      2374      2363        0    0    0 01:50:11           87      117 N/A

Total number of neighbors 4
cumulus@leaf01:mgmt:~$
```
Verify EVPN VNI entries (use per VNI command):
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10
                   operational  applied
-----------------  -----------  -------
route-advertise
  default-gateway  off
  svi-ip           off
[remote-vtep]      10.10.10.2
[remote-vtep]      10.10.10.3
[remote-vtep]      10.10.10.4
bridge-domain      br_default
host-count         12
local-vtep         10.10.10.1
mac-count          10
multicast-group    224.1.1.10
remote-vtep-count  3
tenant-vrf         RED
vlan               10
vxlan-interface    vxlan48 
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 20
                   operational  applied
-----------------  -----------  -------
route-advertise
  default-gateway  off
  svi-ip           off
[remote-vtep]      10.10.10.2
[remote-vtep]      10.10.10.3
[remote-vtep]      10.10.10.4
bridge-domain      br_default
host-count         12
local-vtep         10.10.10.1
mac-count          10
multicast-group    224.1.1.20
remote-vtep-count  3
tenant-vrf         RED
vlan               20
vxlan-interface    vxlan48  
```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 30
                   operational  applied
-----------------  -----------  -------
route-advertise
  default-gateway  off
  svi-ip           off
[remote-vtep]      10.10.10.2
[remote-vtep]      10.10.10.3
[remote-vtep]      10.10.10.4
bridge-domain      br_default
host-count         12
local-vtep         10.10.10.1
mac-count          10
multicast-group    224.1.1.30
remote-vtep-count  3
tenant-vrf         BLUE
vlan               30
vxlan-interface    vxlan48  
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
* 20         L2   10.10.10.1:2          65101:20                  65101:20                                            RED
* 30         L2   10.10.10.1:8          65101:30                  65101:30                                            BLUE
* 10         L2   10.10.10.1:9          65101:10                  65101:10                                            RED
* 4002       L3   10.10.10.1:6          65101:4002                65101:4002                                          BLUE
* 4001       L3   10.10.10.1:7          65101:4001                65101:4001                                          RED
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show evpn vni'
VNI        Type VxLAN IF              # MACs   # ARPs   # Remote VTEPs  Tenant VRF
10         L2   vxlan48               10       10       3               RED
30         L2   vxlan48               10       10       3               BLUE
20         L2   vxlan48               10       10       3               RED
4001       L3   vxlan99               3        3        n/a             RED
4002       L3   vxlan99               3        3        n/a             BLUE
```

Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  age   bridge-domain  entry-type    interface   last-update  MAC address        remote-dst       src-vni  vlan
--------  ----  -------------  ------------  ----------  -----------  -----------------  ---------------  -------  ----
1         2352  br_default     static        bond1       2352         4a:b0:2d:c1:44:f1                            10
2         148   br_default     static        bond1       1576         48:b0:2d:c1:44:f1                            10
3         8     br_default     static        bond1       2358         4a:b0:2d:d2:3c:d9                            10
4         2483  br_default     permanent     bond1       2483         48:b0:2d:6d:1f:50
5         2350  br_default     extern_learn  vxlan48     2350         4a:b0:2d:dd:41:43                            20
6         2350  br_default     extern_learn  vxlan48     2350         4a:b0:2d:6e:44:7f                            30
7         2350  br_default     extern_learn  vxlan48     2350         4a:b0:2d:82:8e:93                            10
8         2352  br_default     extern_learn  vxlan48     2352         4a:b0:2d:ec:33:58                            30
9         2352  br_default     extern_learn  vxlan48     2352         4a:b0:2d:46:22:11                            10
10        2352  br_default     extern_learn  vxlan48     2352         4a:b0:2d:55:fc:e8                            20
11        2355  br_default     extern_learn  vxlan48     2355         48:b0:2d:46:22:11                            10
12        2355  br_default     extern_learn  vxlan48     2355         48:b0:2d:55:fc:e8                            20
13        2358  br_default     extern_learn  vxlan48     2358         48:b0:2d:ec:33:58                            30
14        2477  br_default     extern_learn  vxlan48     2349         44:38:39:22:01:0d                            10
15        2477  br_default     extern_learn  vxlan48     2477         44:38:39:22:01:0d                            30
16        2477  br_default     extern_learn  vxlan48     2350         44:38:39:22:01:0d                            20
17        2480  br_default     extern_learn  vxlan48     2480         44:38:39:22:01:0e                            20
18        2480  br_default     extern_learn  vxlan48     2349         44:38:39:22:01:0e                            30
19        2480  br_default     extern_learn  vxlan48     2480         44:38:39:22:01:0e                            10
20        2480  br_default     extern_learn  vxlan48     1            44:38:39:22:01:0c                            20
21        2480  br_default     extern_learn  vxlan48     2480         44:38:39:22:01:0c                            30
22        2480  br_default     extern_learn  vxlan48     148          44:38:39:22:01:0c                            10
23        2483  br_default     permanent     vxlan48     2483         fe:d8:0f:48:7f:4f
24        2352                 extern_learn  vxlan48     2352         4a:b0:2d:55:fc:e8  nhid: 536870917  20
25        2355                 extern_learn  vxlan48     1491         48:b0:2d:55:fc:e8  nhid: 536870917  20
26        2484                 permanent     vxlan48     2            00:00:00:00:00:00  224.1.1.20       20
27        2477                 extern_learn  vxlan48     2355         44:38:39:22:01:0d  10.10.10.3       20
28        2352                 extern_learn  vxlan48     2352         4a:b0:2d:46:22:11  nhid: 536870920  10
29        2355                 extern_learn  vxlan48     2355         48:b0:2d:46:22:11  nhid: 536870920  10
30        2480                 extern_learn  vxlan48     148          44:38:39:22:01:0c  10.10.10.2       10
31        2350                 extern_learn  vxlan48     2350         4a:b0:2d:6e:44:7f  nhid: 536870921  30
32        2480                 extern_learn  vxlan48     2354         44:38:39:22:01:0e  10.10.10.4       30
33        2480                 extern_learn  vxlan48     2480         44:38:39:22:01:0e  10.10.10.4       10
34        2480                 extern_learn  vxlan48     6            44:38:39:22:01:0c  10.10.10.2       20
35        2350                 extern_learn  vxlan48     2350         4a:b0:2d:dd:41:43  nhid: 536870917  20
36        2352                 extern_learn  vxlan48     2352         4a:b0:2d:ec:33:58  nhid: 536870921  30
37        2358                 extern_learn  vxlan48     2358         48:b0:2d:ec:33:58  nhid: 536870921  30
38        2477                 extern_learn  vxlan48     2354         44:38:39:22:01:0d  10.10.10.3       10
39        2484                 permanent     vxlan48     24           00:00:00:00:00:00  224.1.1.30       30
40        2477                 extern_learn  vxlan48     2477         44:38:39:22:01:0d  10.10.10.3       30
41        2480                 extern_learn  vxlan48     2480         44:38:39:22:01:0e  10.10.10.4       20
42        2350                 extern_learn  vxlan48     2350         4a:b0:2d:82:8e:93  nhid: 536870920  10
43        2480                 extern_learn  vxlan48     2480         44:38:39:22:01:0c  10.10.10.2       30
44        2484                 permanent     vxlan48     24           00:00:00:00:00:00  224.1.1.10       10
45        7     br_default     static        bond2       2350         4a:b0:2d:96:45:80                            20
46        2352  br_default     static        bond2       2352         4a:b0:2d:bf:e0:93                            20
47        1     br_default     static        bond2       2355         48:b0:2d:bf:e0:93                            20
48        2483  br_default     permanent     bond2       2483         48:b0:2d:18:92:c1
49        7     br_default     static        bond3       2350         4a:b0:2d:02:31:28                            30
50        2352  br_default     static        bond3       2352         4a:b0:2d:2d:51:76                            30
51        40    br_default     static        bond3       1432         48:b0:2d:2d:51:76                            30
52        2483  br_default     permanent     bond3       2483         48:b0:2d:3a:04:a8
53                             permanent     br_default               00:00:00:00:00:30
54                             permanent     br_default               00:00:00:00:00:10
55                             permanent     br_default               00:00:00:00:00:20
56        2482  br_default     permanent     br_default  2482         00:00:00:00:00:20                            20
57        2482  br_default     permanent     br_default  2482         44:38:39:22:01:0b                            20
58        2482  br_default     permanent     br_default  2482         00:00:00:00:00:10                            10
59        2482  br_default     permanent     br_default  2482         44:38:39:22:01:0b                            10
60        2482  br_default     permanent     br_default  2482         00:00:00:00:00:30                            30
61        2483  br_default     permanent     br_default  2483         44:38:39:22:01:0b                            30
62        2483  br_default     permanent     br_default  2483         44:38:39:22:01:0b                            1
63        2483  br_default     permanent     br_default  2483         44:38:39:22:01:0b                            
```
Verify that `zero MAC` address is present for each L2-VNI and pointing to its BUM flooding multicast group:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table | grep 00:00:00:00:00:00
27        00:00:00:00:00:00        vxlan48     224.1.1.10       10       permanent     12:15:35     0:00:04
40        00:00:00:00:00:00        vxlan48     224.1.1.20       20       permanent     12:15:35     0:00:04
46        00:00:00:00:00:00        vxlan48     224.1.1.30       30       permanent     12:15:35     0:00:05
```
Verify neighbor (ARP) entries are being learned on the border leaves:
```bash
cumulus@border01:mgmt:~$ nv show int neighbor
Interface    IP/IPV6                    LLADR(MAC)         State      Flag
-----------  -------------------------  -----------------  ---------  ----------
eth0         192.168.200.251            48:b0:2d:00:00:01  stale
             192.168.200.1              48:b0:2d:fe:e4:62  reachable
             192.168.200.250            44:38:39:33:01:05  reachable
             fe80::4ab0:2dff:fe00:1     48:b0:2d:00:00:01  reachable  router
swp1         fe80::4ab0:2dff:fe0a:682a  48:b0:2d:0a:68:2a  reachable
swp2         fe80::4ab0:2dff:fe7e:d00   48:b0:2d:7e:0d:00  reachable
swp3         fe80::4ab0:2dff:fe8b:e03   48:b0:2d:8b:0e:03  reachable
swp4         fe80::4ab0:2dff:fe20:c356  48:b0:2d:20:c3:56  reachable
swp51        169.254.0.1                48:b0:2d:15:f3:17  permanent
             fe80::4ab0:2dff:fe15:f317  48:b0:2d:15:f3:17  reachable  router
swp52        169.254.0.1                48:b0:2d:3f:f5:92  permanent
             fe80::4ab0:2dff:fe3f:f592  48:b0:2d:3f:f5:92  reachable  router
swp53        169.254.0.1                48:b0:2d:bf:36:96  permanent
             fe80::4ab0:2dff:febf:3696  48:b0:2d:bf:36:96  reachable  router
swp54        169.254.0.1                48:b0:2d:a0:0b:dd  permanent
             fe80::4ab0:2dff:fea0:bdd   48:b0:2d:a0:0b:dd  reachable  router
vlan3159_l3  10.10.10.1                 44:38:39:22:01:0b  noarp      |ext_learn
             10.10.10.4                 44:38:39:22:01:0e  noarp      |ext_learn
             10.10.10.3                 44:38:39:22:01:0d  noarp      |ext_learn
             10.10.10.2                 44:38:39:22:01:0c  noarp      |ext_learn
vlan3607_l3  10.10.10.3                 44:38:39:22:01:0d  noarp      |ext_learn
             10.10.10.2                 44:38:39:22:01:0c  noarp      |ext_learn
             10.10.10.1                 44:38:39:22:01:0b  noarp      |ext_learn
             10.10.10.4                 44:38:39:22:01:0e  noarp      |ext_learn
vxlan99      10.10.10.2                 44:38:39:22:01:0c  noarp      |ext_learn
             10.10.10.3                 44:38:39:22:01:0d  noarp      |ext_learn
             10.10.10.4                 44:38:39:22:01:0e  noarp      |ext_learn
             10.10.10.1                 44:38:39:22:01:0b  noarp      |ext_learn
```

Verify routes are learned over L3VNI for inter-VLAN routed peers on VRFs RED and BLUE:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip route vrf RED'
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 12:22:47
C * 10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 12:22:47
C>* 10.1.10.0/24 is directly connected, vlan10, 12:22:47
B>* 10.1.10.3/32 [20/0] via 10.10.10.2, vlan3159_l3 onlink, weight 1, 00:22:22
B>* 10.1.10.4/32 [20/0] via 10.10.10.3, vlan3159_l3 onlink, weight 1, 00:22:22
B>* 10.1.10.5/32 [20/0] via 10.10.10.4, vlan3159_l3 onlink, weight 1, 00:22:11
C * 10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 12:22:47
C>* 10.1.20.0/24 is directly connected, vlan20, 12:22:47
B>* 10.1.20.3/32 [20/0] via 10.10.10.2, vlan3159_l3 onlink, weight 1, 00:22:22
B>* 10.1.20.4/32 [20/0] via 10.10.10.3, vlan3159_l3 onlink, weight 1, 00:22:22
B>* 10.1.20.5/32 [20/0] via 10.10.10.4, vlan3159_l3 onlink, weight 1, 00:22:11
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
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 12:23:22
C * 10.1.30.0/24 [0/1024] is directly connected, vlan30-v0, 12:23:22
C>* 10.1.30.0/24 is directly connected, vlan30, 12:23:22
B>* 10.1.30.3/32 [20/0] via 10.10.10.2, vlan3607_l3 onlink, weight 1, 00:22:57
B>* 10.1.30.4/32 [20/0] via 10.10.10.3, vlan3607_l3 onlink, weight 1, 00:22:57
B>* 10.1.30.5/32 [20/0] via 10.10.10.4, vlan3607_l3 onlink, weight 1, 00:22:46

```

Verify that the MAC address of the remote server is being populated into EVPN (only VNI 10 is shown for reference):

**Note:** The MAC addresses could be different in your simulation. Choose one of the remote MACs for the EVPN routes in the next command. In our example we used `4a:b0:2d:46:22:11`.

```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10 mac 

LocMobSeq - local mobility sequence, RemMobSeq - remote mobility sequence,
RemoteVtep - Remote Vtep address, Esi - Remote Esi

MAC address        Type    State  LocMobSeq  RemMobSeq  Interface  RemoteVtep  Esi
-----------------  ------  -----  ---------  ---------  ---------  ----------  -----------------------------
4a:b0:2d:46:22:11  remote         0          0                                 03:44:38:39:be:ef:bb:00:00:01
4a:b0:2d:82:8e:93  remote         0          0                                 03:44:38:39:be:ef:bb:00:00:01
4a:b0:2d:c1:44:f1  local          0          0          bond1
4a:b0:2d:d2:3c:d9  local          0          0          bond1
44:38:39:22:01:0b  local          0          0          vlan10
44:38:39:22:01:0c  remote         0          0                     10.10.10.2
44:38:39:22:01:0d  remote         0          0                     10.10.10.3
44:38:39:22:01:0e  remote         0          0                     10.10.10.4
48:b0:2d:46:22:11  remote         0          0                                 03:44:38:39:be:ef:bb:00:00:01
48:b0:2d:c1:44:f1  local          0          0          bond1     
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type 2'| grep 4a:b0:2d:46:22:11
*  [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.3:9
*  [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.3:9
*> [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.3:9
*  [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.3:9
*> [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.4:9
*  [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.4:9
*  [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.4:9
*  [2]:[0]:[48]:[4a:b0:2d:46:22:11] RD 10.10.10.4:9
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
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.10.0 (Linux Kernel 5.10.079-1+cl5.10.0u25)"
```
You can examine all MIBs by running `snmpwalk` command:
```bash
ubuntu@oob-mgmt-server:~$ snmpwalk -v2c -c public 192.168.200.6 | head
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.10.0 (Linux Kernel 5.10.079-1+cl5.10.0u25)"
iso.3.6.1.2.1.1.2.0 = OID: iso.3.6.1.4.1.40310
iso.3.6.1.2.1.1.3.0 = Timeticks: (1029673) 2:51:36.73
iso.3.6.1.2.1.1.4.0 = STRING: "root"
iso.3.6.1.2.1.1.5.0 = STRING: "leaf01"
iso.3.6.1.2.1.1.6.0 = STRING: "Unknown"
iso.3.6.1.2.1.1.7.0 = INTEGER: 72
iso.3.6.1.2.1.1.8.0 = Timeticks: (5) 0:00:00.05
iso.3.6.1.2.1.1.9.1.2.1 = OID: iso.3.6.1.6.3.10.3.1.1
iso.3.6.1.2.1.1.9.1.2.2 = OID: iso.3.6.1.6.3.11.3.1.1
```
Check out all Cumulus-supported [MIBs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Supported-MIBs/).

You can use MIB names instead of OIDs, which greatly improves the readability of the snmpd.conf file. You enable this by installing the `snmp-mibs-downloader`, which downloads SNMP MIBs to the switch before enabling traps. Check out the [MIB to OID Translation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP-Traps/#enable-mib-to-oid-translation) tool for more information.

### Syslog

Check that the switches send Syslog messages to the Syslog server (`oob-mgmt-server`):
```bash
ubuntu@oob-mgmt-server:~$ sudo cat /var/log/syslog | grep 192.168.200.6
Sep 21 09:54:45 oob-mgmt-server dhcpd[2583]: DHCPOFFER on 192.168.200.6 to 44:38:39:22:01:01 via eth1
Sep 21 09:54:45 oob-mgmt-server dhcpd[2583]: DHCPREQUEST for 192.168.200.6 (192.168.200.1) from 44:38:39:22:01:01 via eth1
Sep 21 09:54:45 oob-mgmt-server dhcpd[2583]: DHCPACK on 192.168.200.6 to 44:38:39:22:01:01 via eth1
```
Cumulus Linux sends logs through `rsyslog`, which writes them to files in the local `/var/log` directory. There are default rules in the `/etc/rsyslog.d/` directory such as `10-rules.conf`, `20-clagd.conf`, `22-linkstate.conf` and more. Check out [Syslog documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) for more information.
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
Total Sessions      : 48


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
cumulus@leaf01:mgmt:~$ netq check evpn
evpn check result summary:

Total nodes         : 6
Checked nodes       : 6
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Total VNIs          : 5
Failed EVPN Sessions: 0
Total EVPN Sessions : 24


EVPN BGP Session Test            : passed
EVPN VNI Type Consistency Test   : passed
EVPN Type 2 Test                 : skipped
EVPN Type 3 Test                 : passed
EVPN Session Test                : passed
Vlan Consistency Test            : passed
Vrf Consistency Test             : passed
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
Network connectivity checks using `netq trace` and other validations (e.g. `netq check vxlan`) could be limited, incorrect or not functional in EVPN-MH scenarios. NetQ doesn't support EVPN-MH nor PIM BUM traffic replication yet. 

<!-- AIR:page -->


## Automation

In case you want to make configuration changes or re-apply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook (fully/specific roles) stored on the `oob-mgmt-server`. 

1. Login to the `oob-mgmt-server`
2. Enter to the `Cumulus-Linux-demo` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd Cumulus-Linux-demo/
```
3. Make sure you are on the `evpn_demo_nvue_5.10` branch:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git status | grep evpn_demo_nvue_5.10
On branch evpn_demo_nvue_5.10
Your branch is up to date with 'origin/evpn_demo_nvue_5.10'.
```
*In case you are on another branch, use the `git checkout` command to move the `evpn_demo_nvue_5.10` branch*
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git checkout evpn_demo_nvue_5.10
```
4. Verify `oob-mgmt-server` still can connect to all topology devices using the ansible `ping` module:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible pod1 -i inventories/evpn_mh/hosts -m ping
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
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_mh/hosts
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in the `config/` folder of the inventory 
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ cd inventories/evpn_mh/config
```

<!-- AIR:tour -->
?cache=8