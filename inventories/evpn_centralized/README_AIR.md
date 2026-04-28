<!-- AIR:tour -->

# Topology

![air_simulation](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.13/CL_demo_reference_topology.png?ref_type=heads&inline=false) 

# EVPN Centralized Routing

This environment demonstrates a best-practice configuration for deploying centralized inter-VLAN routing using EVPN control plane. In this demo, we use the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) to set the [EVPN Centralized Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Configuration-Examples/#evpn-centralized-routing) configuration on a redundanent pair of active-active gateway ToR switches and VXLAN-EVPN fabric.

When using the EVPN centralized routing model, only a specific VTEP is set as the default gateway of a particular subnet within the EVPN fabric. In most cases, an active-active pair of VTEPs is set as the default gateway with an anycast IP and MAC addresses for each subnet to provide redundancy.  

When a host in a particular subnet wants to communicate with a host in another subnet, its traffic must go through the default gateway VTEP(s). The traffic is bridged from the ingress VTEP (ToR) to the default gateways VTEP over the corresponding VXLAN tunnel, decapsulated on the gateway VTEP, routed to the destination subnet, and bridged again using the new VXLAN tunnel to the destination host VTEP.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.

## Features and Services

This demo includes the following features and services:

 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) L2 server redundancy 
 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundancy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * [Graceful-Restart](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-3/Border-Gateway-Protocol-BGP/Optional-BGP-Configuration/#graceful-bgp-restart)
 * [BFD](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-3/Bidirectional-Forwarding-Detection-BFD/)
 * Management and default [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [EVPN Centralized Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#centralized-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service

<!-- AIR:page -->

## Demo Topology Information 

### Devices

The topology consist of 10 switches running Cumulus Linux 5.13.1, 8 Ubuntu servers and 2 firewalls (Ubuntu).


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

**Note:** `server07`, `server08`, `fw1` and `fw2` are connected to the border leaves but have no configuration. They exist in the topology for your convenience in case you want to try other technologies and configurations related to this type of EVPN environment. 

<!-- AIR:page -->

### IPAM

#### Hosts

| __Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__    |
| ---------   | ------------- | ------- | -------- | ----------------- |
| server01    | eth0          | mgmt.   |          | 192.168.200.10/24 |
|             | uplink        | default | 10       | 10.1.10.101/24    |
| server02    | eth0          | mgmt.   |          | 192.168.200.11/24 |
|             | uplink        | default | 20       | 10.1.20.102/24    |
| server03    | eth0          | mgmt.   |          | 192.168.200.12/24 |
|             | uplink        | default | 30       | 10.1.30.103/24    |
| server04    | eth0          | mgmt.   |          | 192.168.200.13/24 |
|             | uplink        | default | 10       | 10.1.10.104/24    |
| server05    | eth0          | mgmt.   |          | 192.168.200.14/24 |
|             | uplink        | default | 20       | 10.1.20.105/24    |
| server06    | eth0          | mgmt.   |          | 192.168.200.15/24 |
|             | uplink        | default | 30       | 10.1.30.106/24    |
| server07    | eth0          | mgmt.   |          | 192.168.200.18/24 |
| server08    | eth0          | mgmt.   |          | 192.168.200.19/24 |
| fw1         | eth0          | mgmt.   |          | 192.168.200.20/24 |
| fw2         | eth0          | mgmt.   |          | 192.168.200.21/24 |

#### Switches

| __Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__    |
| ---------   | ------------- | ------- | -------- | ----------------- |
| leaf01      | eth0          | mgmt.   |          | 192.168.200.6/24  |
|             | bond1         | default | 10       |                   |
|             | bond2         | default | 20       |                   |
|             | bond3         | default | 30       |                   |
|             | lo            | default |          | 10.10.10.1/32     |
|             | vxlan-anycast |         |          | 10.0.1.12/32      |
| leaf02      | eth0          | mgmt.   |          | 192.168.200.7/24  |
|             | bond1         | default | 10       |                   |
|             | bond2         | default | 20       |                   |
|             | bond3         | default | 30       |                   |
|             | lo            | default |          | 10.10.10.2/32     |
|             | vxlan-anycast |         |          | 10.0.1.12/32      |
| leaf03      | eth0          | mgmt.   |          | 192.168.200.8/24  |
|             | bond1         | default | 10       |                   |
|             | bond2         | default | 20       |                   |
|             | bond3         | default | 30       |                   |
|             | lo            | default |          | 10.10.10.3/32     |
|             | vxlan-anycast |         |          | 10.0.1.34/32      |
| leaf04      | eth0          | mgmt.   |          | 192.168.200.9/24  |
|             | bond1         | default | 10       |                   |
|             | bond2         | default | 20       |                   |
|             | bond3         | default | 30       |                   |
|             | lo            | default |          | 10.10.10.4/32     |
|             | vxlan-anycast |         |          | 10.0.1.34/32      |
| border01    | eth0          | mgmt.   |          | 192.168.200.16/24 |
|             | vlan10        | default | 10       | 10.1.10.3/24      |
|             | vlan10-v0     | default | 10       | 10.1.10.1/24      |
|             | vlan20        | default | 20       | 10.1.20.3/24      |
|             | vlan20-v0     | default | 20       | 10.1.20.1/24      |
|             | vlan30        | default | 30       | 10.1.30.3/24      |
|             | vlan30-v0     | default | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.63/32    |
|             | vxlan-anycast |         |          | 10.0.1.255/32     |
| border02    | eth0          | mgmt.   |          | 192.168.200.17/24 |
|             | vlan10        | default | 10       | 10.1.10.2/24      |
|             | vlan10-v0     | default | 10       | 10.1.10.1/24      |
|             | vlan20        | default | 20       | 10.1.20.2/24      |
|             | vlan20-v0     | default | 20       | 10.1.20.1/24      |
|             | vlan30        | default | 30       | 10.1.30.2/24      |
|             | vlan30-v0     | default | 30       | 10.1.30.1/24      |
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

Log into `server01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server01
ubuntu@server01's password: 
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-164-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 * Strictly confined Kubernetes makes edge and IoT secure. Learn how MicroK8s
   just raised the bar for easy, resilient and secure K8s cluster deployment.

   https://ubuntu.com/engage/secure-kubernetes-at-the-edge

Expanded Security Maintenance for Applications is not enabled.

0 updates can be applied immediately.

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


The list of available updates is more than a week old.
To check for new updates run: sudo apt update
New release '24.04.4 LTS' available.
Run 'do-release-upgrade' to upgrade to it.


#########################################################
#      You are successfully logged in to: server01      #
#########################################################
```

Check `server04` reachability to validate L2 intra-VLAN connectivity:
```bash
ubuntu@server01:~$ ping 10.1.10.104 -c 3
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=2.84 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=1.53 ms
64 bytes from 10.1.10.104: icmp_seq=3 ttl=64 time=1.49 ms

--- 10.1.10.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 1.495/1.960/2.848/0.628 ms
```

Check `server02`, `server03`, `server05` and `server06` reachability to validate L3 inter-VLAN connectivity via the default gateways:
```bash
ubuntu@server01:~$ for srv in {20.102,30.103,20.105,30.106} ; do ping 10.1.${srv} -c 3; done
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=4.31 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=2.06 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=2.03 ms

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 2.037/2.806/4.314/1.067 ms
PING 10.1.30.103 (10.1.30.103) 56(84) bytes of data.
64 bytes from 10.1.30.103: icmp_seq=1 ttl=63 time=3.19 ms
64 bytes from 10.1.30.103: icmp_seq=2 ttl=63 time=2.13 ms
64 bytes from 10.1.30.103: icmp_seq=3 ttl=63 time=2.04 ms

--- 10.1.30.103 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 2.046/2.460/3.198/0.523 ms
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
64 bytes from 10.1.20.105: icmp_seq=1 ttl=63 time=2.75 ms
64 bytes from 10.1.20.105: icmp_seq=2 ttl=63 time=2.19 ms
64 bytes from 10.1.20.105: icmp_seq=3 ttl=63 time=2.36 ms

--- 10.1.20.105 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 2.196/2.437/2.752/0.239 ms
PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
64 bytes from 10.1.30.106: icmp_seq=1 ttl=63 time=2.84 ms
64 bytes from 10.1.30.106: icmp_seq=2 ttl=63 time=2.05 ms
64 bytes from 10.1.30.106: icmp_seq=3 ttl=63 time=2.22 ms

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 2.052/2.375/2.845/0.340 ms
```

<!-- AIR:page -->

### Switches Configuration 

Although Cumulus Linux 5.13.1 uses NVUE configuration commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01`. As the border leaves are the default gateway VTEPs, they will host the SVI (and VRR) as subnets gateway which is advertised using the `nv set evpn route-advertise default-gateway on` command. 

**Note:** Only the unique configuration related to the border leaf will be shown on `border01` as a reference.

Configuration of `leaf01`: 
```bash
cumulus@leaf01:mgmt:~$ nv config show
```
[Configuration backup](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/blob/evpn_demo_nvue_5.13/inventories/evpn_centralized/config/leaf01/etc/nvue.d/startup.yaml)
Border leaf extra configuration (VLAN gateway and routing):
```bash
cumulus@border01:mgmt:~$ nv config show
- set:
...
...
    evpn:
      enable: on
      route-advertise:
        default-gateway: on
        svi-ip: on
...
...
      vlan10:
        ip:
          address:
            10.1.10.3/24: {}
          vrr:
            address:
              10.1.10.1/24: {}
            mac-address: 00:00:00:00:00:10
        vlan: 10
      vlan10,20,30:
        ip:
          vrr:
            enable: on
            state:
              up: {}
        type: svi
      vlan20:
        ip:
          address:
            10.1.20.3/24: {}
          vrr:
            address:
              10.1.20.1/24: {}
            mac-address: 00:00:00:00:00:20
        vlan: 20
      vlan30:
        ip:
          address:
            10.1.30.3/24: {}
          vrr:
            address:
              10.1.30.1/24: {}
            mac-address: 00:00:00:00:00:30
        vlan: 30
```

You can also check the exact CLI commands set into the system by using the `nv config show -o commands` command:

```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands
```
[Configuration backup of nv set config](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/blob/evpn_demo_nvue_5.13/inventories/evpn_centralized/config/leaf01/startup_set.yaml)


```bash
cumulus@border01:mgmt:~$ nv config show -o commands
...
...
nv set evpn route-advertise default-gateway on
nv set evpn route-advertise svi-ip on
...
...
nv set interface vlan10 ip address 10.1.10.3/24
nv set interface vlan10 ip vrr address 10.1.10.1/24
nv set interface vlan10 ip vrr mac-address 00:00:00:00:00:10
nv set interface vlan10 vlan 10
nv set interface vlan10,20,30 ip vrr enable on
nv set interface vlan10,20,30 ip vrr state up
nv set interface vlan10,20,30 type svi
nv set interface vlan20 ip address 10.1.20.3/24
nv set interface vlan20 ip vrr address 10.1.20.1/24
nv set interface vlan20 ip vrr mac-address 00:00:00:00:00:20
nv set interface vlan20 vlan 20
nv set interface vlan30 ip address 10.1.30.3/24
nv set interface vlan30 ip vrr address 10.1.30.1/24
nv set interface vlan30 ip vrr mac-address 00:00:00:00:00:30
nv set interface vlan30 vlan 30
```

To view the startup-configuration, you can print the `startup.yaml` file by `sudo cat /etc/nvue.d/startup.yaml`.

**Note:** NVUE is a declarative CLI that allows you to handle switch configuration as a regular Git repository. It uses a Git-based configuration engine to enable commit, revert, branch, stash and diff behaviors. Check out the [Configuration Management Commands](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/#configuration-management-commands) for more information.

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
1             10,20,30

Bridge Port Info:
Port           State
-------------- ---------------
bond1          forwarding
bond2          forwarding
bond3          forwarding
peerlink       forwarding
vxlan48        forwarding

cumulus@leaf01:mgmt:~$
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
peer-priority   1000                                        
backup-active   True                                        
local-id        48:b0:2d:a0:7e:37                           
peer-id         48:b0:2d:89:11:9e                           
local-role      secondary                                   
peer-role       primary                                     
peer-interface  peerlink.4094                               
peer-alive      True                                        
backup-reason                                               
anycast-ip      10.0.1.12     
```

Verify MLAG interfaces state:
```bash
cumulus@leaf01:mgmt:~$ clagctl
The peer is alive
     Our Priority, ID, and Role: 1000 48:b0:2d:a0:7e:37 secondary
    Peer Priority, ID, and Role: 1000 48:b0:2d:89:11:9e primary
          Peer Interface and IP: peerlink.4094 fe80::4ab0:2dff:fe89:119e (linklocal)
               VxLAN Anycast IP: 10.0.1.12
                      Backup IP: 10.10.10.2 (active)
                     System MAC: 44:38:39:be:ef:aa

CLAG Interfaces
Our Interface      Peer Interface     CLAG Id   Conflicts              Proto-Down Reason
----------------   ----------------   -------   --------------------   -----------------
           bond1   bond1              1         -                      -              
           bond2   bond2              2         -                      -              
           bond3   bond3              3         -                      -              
         vxlan48   vxlan48            -         -                      -              

```

```bash
cumulus@border01:mgmt:~$ clagctl
The peer is alive
     Our Priority, ID, and Role: 1000 48:b0:2d:b5:51:c7 primary
    Peer Priority, ID, and Role: 32768 48:b0:2d:6f:9a:39 secondary
          Peer Interface and IP: peerlink.4094 fe80::4ab0:2dff:fe6f:9a39 (linklocal)
               VxLAN Anycast IP: 10.0.1.255
                      Backup IP: 10.10.10.64 (active)
                     System MAC: 44:38:39:be:ef:ff

CLAG Interfaces
Our Interface      Peer Interface     CLAG Id   Conflicts              Proto-Down Reason
----------------   ----------------   -------   --------------------   -----------------
         vxlan48   vxlan48            -         -                      -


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
clag-pkg-version        1.6.0-cl5.13.0u3           1.6.0-cl5.13.0u3           -                
clag-protocol-version   1.8.0                      1.8.0                      -                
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
Interface  Parameter         LocalValue         PeerValue          Conflict
---------  ----------------  -----------------  -----------------  --------
bond1      clag-id           1                  1                  -       
           lacp-partner-mac  0a:f2:de:1f:f7:4e  0a:f2:de:1f:f7:4e  -       
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -       
           vlan-id           10                 10                 -       
           native-vlan       10                 10                 -       
           master            br_default         NOT-SYNCED         -       
           mtu               9216               9216               -       
           bridge-learning   yes                yes                -       
           bpdu-guard        on                 on                 -       
           restricted-role   no                 no                 -       
bond2      clag-id           2                  2                  -       
           lacp-partner-mac  06:49:84:fd:46:59  06:49:84:fd:46:59  -       
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -       
           vlan-id           20                 20                 -       
           native-vlan       20                 20                 -       
           master            br_default         NOT-SYNCED         -       
           mtu               9216               9216               -       
           bridge-learning   yes                yes                -       
           bpdu-guard        on                 on                 -       
           restricted-role   no                 no                 -       
bond3      clag-id           3                  3                  -       
           lacp-partner-mac  7e:bc:eb:04:af:9a  7e:bc:eb:04:af:9a  -       
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -       
           vlan-id           30                 30                 -       
           native-vlan       30                 30                 -       
           master            br_default         NOT-SYNCED         -       
           mtu               9216               9216               -       
           bridge-learning   yes                yes                -       
           bpdu-guard        on                 on                 -       
           restricted-role   no                 no                 -       
vxlan48    vxlan-intf        vxlan48            vxlan48            -       
           vni               10, 20, 30         10, 20, 30         -       
           vlan              10, 20, 30         10, 20, 30         -       
           master            br_default         NOT-SYNCED         -       
           bpdu-guard        on                 on                 -       
           restricted-role   no                 no                 -       
```

```bash
cumulus@border01:mgmt:~$   nv show interface --view=mlag-cc
Interface  Parameter   LocalValue  PeerValue   Conflict
---------  ----------  ----------  ----------  --------
vxlan48    master      br_default  NOT-SYNCED  -
           vlan        10, 20, 30  10, 20, 30  -
           vni         10, 20, 30  10, 20, 30  -
           vxlan-intf  vxlan48     vxlan48     -
```
On any MLAG configuration change, Cumulus Linux automatically validates the corresponding parameters on both MLAG peers and takes action based on the type of conflict it sees. For every conflict, the `/var/log/clagd.log` file records a log message. For more information about MLAG consistency-checker and other MLAG validations, check out the [MLAG Troubleshooting](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#troubleshooting) section in Cumulus Linux documentation.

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
cumulus@leaf01:mgmt:~$ nv show vrf default router bgp neighbor

AS - Remote Autonomous System, PeerEstablishedTime - Peer established time in
UTC format, UpTime - Last connection reset time in days,hours:min:sec, Afi-Safi
- Address family, PfxSent - Transmitted prefix counter, PfxRcvd - Recieved
prefix counter

Neighbor       AS     State        PeerEstablishedTime   UpTime   MsgRcvd  MsgSent  Afi-Safi      PfxSent  PfxRcvd
-------------  -----  -----------  --------------------  -------  -------  -------  ------------  -------  -------
peerlink.4094  65102  established  2026-04-28T07:47:08Z  0:30:15  681      686      ipv4-unicast  16       15     
                                                                                    l2vpn-evpn    72       60     
swp51          65100  established  2026-04-28T07:47:05Z  0:30:15  691      688      ipv4-unicast  16       12     
                                                                                    l2vpn-evpn    72       60     
swp52          65100  established  2026-04-28T07:47:05Z  0:30:15  691      688      ipv4-unicast  16       12     
                                                                                    l2vpn-evpn    72       60     
swp53          65100  established  2026-04-28T07:47:05Z  0:30:15  691      688      ipv4-unicast  16       12     
                                                                                    l2vpn-evpn    72       60     
swp54          65100  established  2026-04-28T07:47:05Z  0:30:15  691      688      ipv4-unicast  16       12     
                                                                                    l2vpn-evpn    72       60 
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp sum'

IPv4 Unicast Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 18
RIB entries 31, using 6944 bytes of memory
Peers 5, using 100 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       686       691        0    0    0 00:30:27           15       16 N/A
spine01(swp51)        4      65100       696       693        0    0    0 00:30:30           12       16 N/A
spine02(swp52)        4      65100       696       693        0    0    0 00:30:30           12       16 N/A
spine03(swp53)        4      65100       696       693        0    0    0 00:30:30           12       16 N/A
spine04(swp54)        4      65100       696       693        0    0    0 00:30:30           12       16 N/A

Total number of neighbors 5

L2VPN EVPN Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 0
RIB entries 35, using 7840 bytes of memory
Peers 5, using 100 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       686       691        0    0    0 00:30:27           60       72 N/A
spine01(swp51)        4      65100       696       693        0    0    0 00:30:30           60       72 N/A
spine02(swp52)        4      65100       696       693        0    0    0 00:30:30           60       72 N/A
spine03(swp53)        4      65100       696       693        0    0    0 00:30:30           60       72 N/A
spine04(swp54)        4      65100       696       693        0    0    0 00:30:30           60       72 N/A

Total number of neighbors 5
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
[remote-vtep]      10.0.1.255          
vlan               10                  
bridge-domain      br_default          
tenant-vrf         default             
vxlan-interface    vxlan48             
mac-count          9                   
host-count         6                   
remote-vtep-count  2                   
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
[remote-vtep]      10.0.1.255          
vlan               20                  
bridge-domain      br_default          
tenant-vrf         default             
vxlan-interface    vxlan48             
mac-count          9                   
host-count         6                   
remote-vtep-count  2                   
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
[remote-vtep]      10.0.1.255          
vlan               30                  
bridge-domain      br_default          
tenant-vrf         default             
vxlan-interface    vxlan48             
mac-count          9                   
host-count         6                   
remote-vtep-count  2                   
local-vtep         10.0.1.12     
```
Or using the NVUE global command:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp evpn vni'
Advertise Gateway Macip: Disabled
Advertise SVI Macip: Disabled
Advertise All VNI flag: Enabled
BUM flooding: Head-end replication
VXLAN flooding: Enabled
Number of L2 VNIs: 3
Number of L3 VNIs: 0
Flags: * - Kernel
  VNI        Type RD                    Import RT                 Export RT                 MAC-VRF Site-of-Origin    Tenant VRF
* 20         L2   10.10.10.1:2          65101:20                  65101:20                                            default
* 30         L2   10.10.10.1:3          65101:30                  65101:30                                            default
* 10         L2   10.10.10.1:4          65101:10                  65101:10                                            default

```
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni

NumMacs - Number of MACs (local and remote) known for this VNI, NumArps - Number
of ARPs (IPv4 and IPv6, local and remote) known for this VNI , NumRemVteps -
Number of Remote Vteps, Bridge - Bridge to which the vni belongs, Vlan - VLAN
assoicated to MAC

VNI  NumMacs  NumArps  NumRemVteps  TenantVrf  Bridge      Vlan
---  -------  -------  -----------  ---------  ----------  ----
10   9        6        2            default    br_default  10  
20   9        6        2            default    br_default  20  
30   9        6        2            default    br_default  30 
```


Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  MAC address        vlan  interface   remote-dst  src-vni  entry-type    last-update  age    
--------  -----------------  ----  ----------  ----------  -------  ------------  -----------  -------
1         48:b0:2d:a0:7e:37  1     peerlink                         permanent     0:32:04      0:32:04
2         48:b0:2d:a0:7e:37        peerlink                         permanent     0:32:04      0:32:04
3         0a:f2:de:1f:f7:4e  10    bond1                                          0:01:30      0:31:30
4         4a:b0:2d:fb:0c:5b  10    bond1                                          0:00:06      0:31:37
5         4a:b0:2d:fb:be:cc  10    bond1                                          0:00:16      0:31:47
6         48:b0:2d:f5:c4:15        bond1                            permanent     0:32:04      0:32:04
7         b6:99:7e:38:d3:63  10    vxlan48                          extern_learn  0:31:21      0:04:44
8         76:c8:b6:22:bd:2b  20    vxlan48                          extern_learn  0:31:23      0:31:23
9         da:d9:5c:b4:ee:70  30    vxlan48                          extern_learn  0:31:32      0:31:32
10        4a:b0:2d:6b:40:85  20    vxlan48                          extern_learn  0:31:36      0:31:36
11        4a:b0:2d:63:b0:e1  10    vxlan48                          extern_learn  0:31:36      0:31:36
12        4a:b0:2d:86:31:3d  30    vxlan48                          extern_learn  0:31:36      0:31:36
13        4a:b0:2d:6e:6d:20  10    vxlan48                          extern_learn  0:31:46      0:31:46
14        4a:b0:2d:ca:6a:e7  30    vxlan48                          extern_learn  0:31:46      0:31:46
15        4a:b0:2d:02:84:c8  20    vxlan48                          extern_learn  0:31:46      0:31:46
16        00:00:00:00:00:10  10    vxlan48                          static        0:31:48      0:04:31
17        44:38:39:33:01:0d  10    vxlan48                          extern_learn  0:31:48      0:01:30
18        44:38:39:33:01:0c  10    vxlan48                          static        0:31:48      0:01:32
19        00:00:00:00:00:30  30    vxlan48                          static        0:31:48      0:31:48
20        44:38:39:33:01:0d  30    vxlan48                          extern_learn  0:31:48      0:01:15
21        44:38:39:33:01:0c  30    vxlan48                          static        0:31:48      0:01:16
22        00:00:00:00:00:20  20    vxlan48                          static        0:31:48      0:04:38
23        44:38:39:33:01:0d  20    vxlan48                          extern_learn  0:31:48      0:01:00
24        44:38:39:33:01:0c  20    vxlan48                          static        0:31:48      0:01:01
25        a6:c6:39:5d:5b:b4        vxlan48                          permanent     0:32:04      0:32:04
26        44:38:39:33:01:0c        vxlan48     10.0.1.255  10       static        0:31:48      0:01:32
27        4a:b0:2d:ca:6a:e7        vxlan48     10.0.1.34   30       extern_learn  0:31:46      0:31:46
28        4a:b0:2d:6e:6d:20        vxlan48     10.0.1.34   10       extern_learn  0:31:46      0:31:46
29        44:38:39:33:01:0d        vxlan48     10.0.1.255  10       extern_learn  0:31:48      0:01:30
30        b6:99:7e:38:d3:63        vxlan48     10.0.1.34   10       extern_learn  0:31:21      0:04:44
31        00:00:00:00:00:30        vxlan48     10.0.1.255  30       static        0:31:48      0:31:48
32        00:00:00:00:00:00        vxlan48     10.0.1.34   20       permanent     0:31:48      0:13:29
33        00:00:00:00:00:00        vxlan48     10.0.1.255  20       permanent     0:31:48      0:13:29
34        00:00:00:00:00:00        vxlan48     10.0.1.34   10       permanent     0:31:48      0:04:40
35        00:00:00:00:00:00        vxlan48     10.0.1.255  10       permanent     0:31:48      0:04:40
36        00:00:00:00:00:10        vxlan48     10.0.1.255  10       static        0:31:48      0:04:31
37        00:00:00:00:00:20        vxlan48     10.0.1.255  20       static        0:31:48      0:04:38
38        44:38:39:33:01:0d        vxlan48     10.0.1.255  20       extern_learn  0:31:48      0:01:00
39        4a:b0:2d:63:b0:e1        vxlan48     10.0.1.34   10       extern_learn  0:31:36      0:31:36
40        44:38:39:33:01:0c        vxlan48     10.0.1.255  30       static        0:31:48      0:01:16
41        4a:b0:2d:02:84:c8        vxlan48     10.0.1.34   20       extern_learn  0:31:46      0:31:46
42        76:c8:b6:22:bd:2b        vxlan48     10.0.1.34   20       extern_learn  0:31:23      0:31:23
43        da:d9:5c:b4:ee:70        vxlan48     10.0.1.34   30       extern_learn  0:31:32      0:31:32
44        44:38:39:33:01:0d        vxlan48     10.0.1.255  30       extern_learn  0:31:48      0:01:15
45        4a:b0:2d:86:31:3d        vxlan48     10.0.1.34   30       extern_learn  0:31:36      0:31:36
46        4a:b0:2d:6b:40:85        vxlan48     10.0.1.34   20       extern_learn  0:31:36      0:31:36
47        00:00:00:00:00:00        vxlan48     10.0.1.34   30       permanent     0:31:48      0:00:15
48        00:00:00:00:00:00        vxlan48     10.0.1.255  30       permanent     0:31:48      0:00:15
49        44:38:39:33:01:0c        vxlan48     10.0.1.255  20       static        0:31:48      0:01:01
50        06:49:84:fd:46:59  20    bond2                                          0:01:00      0:31:23
51        4a:b0:2d:82:e9:54  20    bond2                                          0:00:06      0:31:37
52        4a:b0:2d:d0:d2:9a  20    bond2                                          0:00:16      0:31:47
53        48:b0:2d:df:29:b6        bond2                            permanent     0:32:04      0:32:04
54        7e:bc:eb:04:af:9a  30    bond3                                          0:00:15      0:31:25
55        4a:b0:2d:ab:52:15  30    bond3                                          0:00:06      0:31:37
56        4a:b0:2d:3a:01:d5  30    bond3                                          0:00:16      0:31:47
57        48:b0:2d:e6:69:b6        bond3                            permanent     0:32:04      0:32:04
58        44:38:39:22:01:0b  1     br_default                       permanent     0:32:04      0:32:04
59        44:38:39:22:01:0b        br_default                       permanent     0:32:04      0:32:04
```
```bash
cumulus@border01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  MAC address        vlan  interface   remote-dst  src-vni  entry-type    last-update  age    
--------  -----------------  ----  ----------  ----------  -------  ------------  -----------  -------
1         44:38:39:33:01:0d  30    peerlink                         static        0:32:37      0:02:03
2         44:38:39:33:01:0d  20    peerlink                         static        0:32:37      0:01:33
3         44:38:39:33:01:0d  10    peerlink                         static        0:32:37      0:01:18
4         48:b0:2d:96:75:d2  1     peerlink                         permanent     0:32:51      0:32:51
5         48:b0:2d:96:75:d2        peerlink                         permanent     0:32:51      0:32:51
6         b6:99:7e:38:d3:63  10    vxlan48                          extern_learn  0:32:09      0:32:09
7         76:c8:b6:22:bd:2b  20    vxlan48                          extern_learn  0:32:11      0:32:11
8         06:49:84:fd:46:59  20    vxlan48                          extern_learn  0:32:11      0:32:11
9         7e:bc:eb:04:af:9a  30    vxlan48                          extern_learn  0:32:13      0:32:13
10        0a:f2:de:1f:f7:4e  10    vxlan48                          extern_learn  0:32:17      0:32:17
11        da:d9:5c:b4:ee:70  30    vxlan48                          extern_learn  0:32:20      0:32:20
12        4a:b0:2d:6b:40:85  20    vxlan48                          extern_learn  0:32:24      0:32:24
13        4a:b0:2d:63:b0:e1  10    vxlan48                          extern_learn  0:32:24      0:32:24
14        4a:b0:2d:86:31:3d  30    vxlan48                          extern_learn  0:32:24      0:32:24
15        4a:b0:2d:82:e9:54  20    vxlan48                          extern_learn  0:32:25      0:32:25
16        4a:b0:2d:ab:52:15  30    vxlan48                          extern_learn  0:32:25      0:32:25
17        4a:b0:2d:fb:0c:5b  10    vxlan48                          extern_learn  0:32:25      0:32:25
18        4a:b0:2d:6e:6d:20  10    vxlan48                          extern_learn  0:32:34      0:32:34
19        4a:b0:2d:ca:6a:e7  30    vxlan48                          extern_learn  0:32:34      0:32:34
20        4a:b0:2d:02:84:c8  20    vxlan48                          extern_learn  0:32:34      0:32:34
21        4a:b0:2d:fb:be:cc  10    vxlan48                          extern_learn  0:32:35      0:32:35
22        4a:b0:2d:d0:d2:9a  20    vxlan48                          extern_learn  0:32:35      0:32:35
23        4a:b0:2d:3a:01:d5  30    vxlan48                          extern_learn  0:32:35      0:32:35
24        f2:bb:2c:6f:74:bd        vxlan48                          permanent     0:32:51      0:32:51
25        00:00:00:00:00:00        vxlan48     10.0.1.12   10       permanent     0:32:36      0:01:18
26        00:00:00:00:00:00        vxlan48     10.0.1.34   10       permanent     0:32:36      0:01:18
27        4a:b0:2d:6e:6d:20        vxlan48     10.0.1.34   10       extern_learn  0:32:34      0:32:34
28        4a:b0:2d:86:31:3d        vxlan48     10.0.1.34   30       extern_learn  0:32:24      0:32:24
29        4a:b0:2d:6b:40:85        vxlan48     10.0.1.34   20       extern_learn  0:32:24      0:32:24
30        4a:b0:2d:3a:01:d5        vxlan48     10.0.1.12   30       extern_learn  0:32:35      0:32:35
31        76:c8:b6:22:bd:2b        vxlan48     10.0.1.34   20       extern_learn  0:32:11      0:01:36
32        4a:b0:2d:fb:0c:5b        vxlan48     10.0.1.12   10       extern_learn  0:32:25      0:32:25
33        4a:b0:2d:ca:6a:e7        vxlan48     10.0.1.34   30       extern_learn  0:32:34      0:32:34
34        00:00:00:00:00:00        vxlan48     10.0.1.12   20       permanent     0:32:36      0:01:33
35        00:00:00:00:00:00        vxlan48     10.0.1.34   20       permanent     0:32:36      0:01:33
36        06:49:84:fd:46:59        vxlan48     10.0.1.12   20       extern_learn  0:32:11      0:01:51
37        4a:b0:2d:d0:d2:9a        vxlan48     10.0.1.12   20       extern_learn  0:32:35      0:32:35
38        4a:b0:2d:ab:52:15        vxlan48     10.0.1.12   30       extern_learn  0:32:25      0:32:25
39        da:d9:5c:b4:ee:70        vxlan48     10.0.1.34   30       extern_learn  0:32:20      0:02:37
40        0a:f2:de:1f:f7:4e        vxlan48     10.0.1.12   10       extern_learn  0:32:17      0:02:22
41        00:00:00:00:00:00        vxlan48     10.0.1.12   30       permanent     0:32:36      0:02:04
42        00:00:00:00:00:00        vxlan48     10.0.1.34   30       permanent     0:32:36      0:02:04
43        4a:b0:2d:fb:be:cc        vxlan48     10.0.1.12   10       extern_learn  0:32:35      0:32:35
44        4a:b0:2d:82:e9:54        vxlan48     10.0.1.12   20       extern_learn  0:32:25      0:32:25
45        7e:bc:eb:04:af:9a        vxlan48     10.0.1.12   30       extern_learn  0:32:13      0:02:07
46        b6:99:7e:38:d3:63        vxlan48     10.0.1.34   10       extern_learn  0:32:09      0:01:20
47        4a:b0:2d:02:84:c8        vxlan48     10.0.1.34   20       extern_learn  0:32:34      0:32:34
48        4a:b0:2d:63:b0:e1        vxlan48     10.0.1.34   10       extern_learn  0:32:24      0:32:24
49        00:00:00:00:00:10        br_default                       permanent                         
50        00:00:00:00:00:20        br_default                       permanent                         
51        00:00:00:00:00:30        br_default                       permanent                         
52        00:00:00:00:00:30  30    br_default                       permanent     0:32:51      0:32:51
53        44:38:39:33:01:0c  30    br_default                       permanent     0:32:51      0:32:51
54        00:00:00:00:00:20  20    br_default                       permanent     0:32:51      0:32:51
55        44:38:39:33:01:0c  20    br_default                       permanent     0:32:51      0:32:51
56        00:00:00:00:00:10  10    br_default                       permanent     0:32:51      0:32:51
57        44:38:39:33:01:0c  10    br_default                       permanent     0:32:51      0:32:51
58        44:38:39:33:01:0c  1     br_default                       permanent     0:32:51      0:32:51
59        44:38:39:33:01:0c        br_default                       permanent     0:32:51      0:32:51
```

Verify neighbor (ARP) entries are being learned on the border leaves:
```bash
cumulus@border01:mgmt:~$ arp -n
Address                  HWtype  HWaddress           Flags Mask            Iface
192.168.200.251          ether   48:b0:2d:00:00:01   C                     eth0
169.254.0.1              ether   48:b0:2d:de:60:85   CM                    swp52
10.1.30.2                ether   44:38:39:33:01:0d   CM                    vlan30
10.1.20.2                ether   44:38:39:33:01:0d   CM                    vlan20
10.1.20.102              ether   48:b0:2d:b4:29:0f   C                     vlan20-v0
10.1.20.102              ether   48:b0:2d:b4:29:0f   C                     vlan20
10.1.30.106              ether   48:b0:2d:af:68:ee   C                     vlan30
169.254.0.1              ether   48:b0:2d:e7:55:bb   CM                    peerlink.4094
10.1.10.101              ether   48:b0:2d:08:a1:65   C                     vlan10
192.168.200.1            ether   48:b0:2d:50:08:78   C                     eth0
10.1.30.106              ether   48:b0:2d:af:68:ee   C                     vlan30-v0
169.254.0.1              ether   48:b0:2d:4e:9f:bb   CM                    swp53
10.1.10.101              ether   48:b0:2d:08:a1:65   C                     vlan10-v0
192.168.200.250          ether   44:38:39:33:01:05   C                     eth0
10.1.10.2                ether   44:38:39:33:01:0d   CM                    vlan10
169.254.0.1              ether   48:b0:2d:51:a8:09   CM                    swp54
10.1.20.105              ether   48:b0:2d:cd:c9:02   C                     vlan20-v0
10.1.30.103              ether   48:b0:2d:86:54:56   C                     vlan30-v0
10.1.20.105              ether   48:b0:2d:cd:c9:02   C                     vlan20
10.1.30.103              ether   48:b0:2d:86:54:56   C                     vlan30
169.254.0.1              ether   48:b0:2d:0a:3e:13   CM                    swp51

```

Verify routes are learned over the default VRF for inter-VLAN routed peers:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip route vrf default'
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

C>* 10.0.1.12/32 is directly connected, lo, 00:15:27
B>* 10.0.1.34/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:18
B>* 10.0.1.255/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:19
  *                      via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:19
  *                      via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:19
  *                      via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:19
B>* 10.1.10.0/24 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:18
B>* 10.1.20.0/24 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:18
B>* 10.1.30.0/24 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:18
  *                     via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:18
C>* 10.10.10.1/32 is directly connected, lo, 00:15:36
B>* 10.10.10.2/32 [20/0] via fe80::4ab0:2dff:fec2:8cca, peerlink.4094, weight 1, 00:13:22
B>* 10.10.10.3/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:21
  *                      via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:21
  *                      via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:21
  *                      via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:21
B>* 10.10.10.4/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:21
  *                      via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:21
  *                      via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:21
  *                      via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:21
B>* 10.10.10.63/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:21
  *                       via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:21
  *                       via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:21
  *                       via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:21
B>* 10.10.10.64/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:21
  *                       via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:21
  *                       via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:21
  *                       via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:21
B>* 10.10.10.101/32 [20/0] via fe80::4ab0:2dff:fe16:3918, swp51, weight 1, 00:13:22
B>* 10.10.10.102/32 [20/0] via fe80::4ab0:2dff:fe3b:899f, swp52, weight 1, 00:13:22
B>* 10.10.10.103/32 [20/0] via fe80::4ab0:2dff:febe:9a3a, swp53, weight 1, 00:13:21
B>* 10.10.10.104/32 [20/0] via fe80::4ab0:2dff:fe1f:5d28, swp54, weight 1, 00:13:22
cumulus@leaf01:mgmt:~$

...
```
```bash
cumulus@border01:mgmt:~$ sudo vtysh -c 'show ip route vrf default'
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

B>* 10.0.1.12/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:51
  *                     via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:51
  *                     via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:51
  *                     via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:51
B>* 10.0.1.34/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:49
  *                     via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:49
  *                     via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:49
  *                     via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:49
C>* 10.0.1.255/32 is directly connected, lo, 00:17:03
C * 10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 00:16:59
C>* 10.1.10.0/24 is directly connected, vlan10, 00:16:59
C * 10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 00:16:59
C>* 10.1.20.0/24 is directly connected, vlan20, 00:16:59
C   10.1.30.0/24 [0/1024] is directly connected, vlan30-v0, 00:16:59
C>* 10.1.30.0/24 is directly connected, vlan30, 00:16:59
B>* 10.10.10.1/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:51
B>* 10.10.10.2/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:51
B>* 10.10.10.3/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:52
  *                      via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:52
  *                      via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:52
  *                      via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:52
B>* 10.10.10.4/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:51
  *                      via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:51
C>* 10.10.10.63/32 is directly connected, lo, 00:17:11
B>* 10.10.10.64/32 [20/0] via fe80::4ab0:2dff:fe6f:9a39, peerlink.4094, weight 1, 00:14:51
B>* 10.10.10.101/32 [20/0] via fe80::4ab0:2dff:fe48:5fd2, swp51, weight 1, 00:14:52
B>* 10.10.10.102/32 [20/0] via fe80::4ab0:2dff:fea1:cfb5, swp52, weight 1, 00:14:52
B>* 10.10.10.103/32 [20/0] via fe80::4ab0:2dff:fe6e:1c0f, swp53, weight 1, 00:14:52
B>* 10.10.10.104/32 [20/0] via fe80::4ab0:2dff:fef4:4427, swp54, weight 1, 00:14:52
cumulus@border01:mgmt:~$

```


Verify that MAC addresses of the remote server and the gateway are being populated into EVPN (only VNI 10 is shown for reference):

**Note:** The MAC addresses could be different in your simulation. Choose one of the remote MACs for the EVPN routes in the next command. In our example we used `4a:b0:2d:c2:2a:3e`.

```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10 mac

LocMobSeq - local mobility sequence, RemMobSeq - remote mobility sequence,
RemoteVtep - Remote Vtep address, Esi - Remote Esi

MAC address        Type    LocMobSeq  RemMobSeq  Interface  RemoteVtep  Esi
-----------------  ------  ---------  ---------  ---------  ----------  ---
00:00:00:00:00:10  remote  0          0                     10.0.1.255     
0a:f2:de:1f:f7:4e  local   0          0          bond1                     
4a:b0:2d:6e:6d:20  remote  0          0                     10.0.1.34      
4a:b0:2d:63:b0:e1  remote  0          0                     10.0.1.34      
4a:b0:2d:fb:0c:5b  local   0          0          bond1                     
4a:b0:2d:fb:be:cc  local   0          0          bond1                     
44:38:39:33:01:0c  remote  0          0                     10.0.1.255     
44:38:39:33:01:0d  remote  0          0                     10.0.1.255     
b6:99:7e:38:d3:63  remote  0          0                     10.0.1.34      

```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type 2' | grep 4a:b0:2d:6e:6d:20
*> [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.3:4
*> [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:6e:6d:20] RD 10.10.10.4:4
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type 2' | grep 00:00:00:00:00:10
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:4
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:4
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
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
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.13.1 (Linux Kernel 5.13.179-1+cl5.13.1u25)"
```
You can examine all MIBs by running `snmpwalk` command:
```bash
ubuntu@oob-mgmt-server:~$ snmpwalk -v2c -c public 192.168.200.6 | head
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.13.1 (Linux Kernel 5.13.179-1+cl5.13.1u25)"
iso.3.6.1.2.1.1.2.0 = OID: iso.3.6.1.4.1.40310
iso.3.6.1.2.1.1.3.0 = Timeticks: (1777064) 4:56:10.64
iso.3.6.1.2.1.1.4.0 = STRING: "root"
iso.3.6.1.2.1.1.5.0 = STRING: "leaf01"
iso.3.6.1.2.1.1.6.0 = STRING: "Unknown"
iso.3.6.1.2.1.1.7.0 = INTEGER: 72
iso.3.6.1.2.1.1.8.0 = Timeticks: (3) 0:00:00.03
iso.3.6.1.2.1.1.9.1.2.1 = OID: iso.3.6.1.6.3.10.3.1.1
iso.3.6.1.2.1.1.9.1.2.2 = OID: iso.3.6.1.6.3.11.3.1.1
```
Check out all Cumulus-supported [MIBs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Supported-MIBs/).  

You can use MIB names instead of OIDs, which greatly improves the readability of the snmpd.conf file. You enable this by installing the `snmp-mibs-downloader`, which downloads SNMP MIBs to the switch before enabling traps. Check out the [MIB to OID Translation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP-Traps/#enable-mib-to-oid-translation) tool for more information.

### Syslog

Check that the switches send syslog messages to the syslog server (`oob-mgmt-server`):
```bash
ubuntu@oob-mgmt-server:~$ sudo cat /var/log/syslog | grep 192.168.200.6
Sep 20 12:47:25 oob-mgmt-server dhcpd[2352]: DHCPOFFER on 192.168.200.6 to 44:38:39:22:01:01 via eth1
Sep 20 12:47:25 oob-mgmt-server dhcpd[2352]: DHCPREQUEST for 192.168.200.6 (192.168.200.1) from 44:38:39:22:01:01 via eth1
Sep 20 12:47:25 oob-mgmt-server dhcpd[2352]: DHCPACK on 192.168.200.6 to 44:38:39:22:01:01 via eth1

```
Cumulus Linux sends logs through `rsyslog`, which writes them to files in the local `/var/log` directory. There are default rules in the `/etc/rsyslog.d/` directory such as `10-rules.conf`, `20-clagd.conf`, `22-linkstate.conf` and more. Check out [Syslog documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-513/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) for more information.
For Syslog server configuration, you can check out the [RSyslog official documentation](https://www.rsyslog.com/doc/master/).

<!-- AIR:page -->

## Automation

In case you want to make configueration changes or re-apply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook (fully/specific roles) stored on the `oob-mgmt-server`. 

1. Login to the `oob-mgmt-server`
2. Enter to the `Cumulus-Linux-demo` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd Cumulus-Linux-demo/
```
3. Make sure you are on the `evpn_demo_nvue_5.13` branch:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git status | grep evpn_demo_nvue_5.13
On branch evpn_demo_nvue_5.13
Your branch is up to date with 'origin/evpn_demo_nvue_5.13'.
```
*In case you are on another branch, use the `git checkout` command to move the `evpn_demo_nvue_5.13` branch*
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ git checkout evpn_demo_nvue_5.13
```
4. Verify `oob-mgmt-server` still can connect to all topology devices using the ansible `ping` module:
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible pod1 -i inventories/evpn_centralized/hosts -m ping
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
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_centralized/hosts
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in the `config/` folder of the inventory 
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ cd inventories/evpn_centralized/config
```

<!-- AIR:tour -->
