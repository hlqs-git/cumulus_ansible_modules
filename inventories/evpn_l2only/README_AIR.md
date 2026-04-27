<!-- AIR:tour -->

# Layer 2 Extension with EVPN ControI Plane

This environment demonstrates a best-practice configuration for deploying an extended layer 2 environment (L2 stretch). This type of network enables layer 2 domains to communicate over layer 3 fabrics with VXLAN tunnels using the EVPN control plane. In this demo, we use the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) to set the [EVPN Layer 2 Extension](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Basic-Configuration/) configuration on a redundanent pair of ToR switches and VXLAN-EVPN fabric.

When layer 2 domains are divided by layer 3 fabrics and need to be stretched over them (e.g. some legacy L2 apps, ESF, etc.), we have to use VXLAN encapsulation to tunnel the layer 2 traffic over the layer 3 underlay network. Each ToR (leaf) is a VTEP and hosts the VLANs (mapped to VNIs) located on its rack. For having an extended layer 2 domain, the same VNI has to be set on all VTEPs where the specific subnet is located.

Using this type of environment doesn't allow inter-VLAN connectivity. Thus, to route between different VNIs, [EVPN Centralized](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Configuration-Examples/#evpn-centralized-routing) or [Distributed Symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) routing need to be used.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.

## Features and Services

This demo includes the following features and services:

 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) L2 server redundancy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * Management and default [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [EVPN Layer 2 Extension](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Basic-Configuration/)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service

<!-- AIR:page -->

## Demo Topology Information 

### Devices

The topology consists of 10 switches running Cumulus Linux 5.10.0, 8 Ubuntu servers and 2 firewalls (Ubuntu).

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

**Note:** `server07`, `server08`, `fw1` and `fw2` are connected to the border leaves but have no configuration. They exist in the topology for your convenience in case you want to try other technologies and configurations related to this type of EVPN environment. `border01` and `border02` are configured with all VXLAN-EVPN configuration (NVE, VNIs, etc.) but doesn't participate in traffic forwarding in this scenario. You can use them to add [Centralized Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#centralized-routing) for example.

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

Log into `server01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server01
ubuntu@server01's password:
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-200-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Mon Mar 13 11:03:25 UTC 2023

  System load:  0.08              Processes:             93
  Usage of /:   24.9% of 9.29GB   Users logged in:       0
  Memory usage: 44%               IP address for eth0:   192.168.200.10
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
Last login: Mon Mar 13 07:38:44 2023 from 192.168.200.1
```

Check `server04` reachability to validate L2 intra-VLAN connectivity:
```bash
ubuntu@server01:~$ ping 10.1.10.104 -c 3
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=2.79 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=1.76 ms
64 bytes from 10.1.10.104: icmp_seq=3 ttl=64 time=1.72 ms

--- 10.1.10.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 1.722/2.093/2.796/0.499 ms
```

Check `server02`, `server03`, `server05` and `server06` reachability to validate that L3 inter-VLAN connectivity is not avaliable:
```bash
ubuntu@server01:~$ for srv in {20.102,30.103,20.105,30.106} ; do ping 10.1.${srv} -c 3; done
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
From 10.1.10.101 icmp_seq=1 Destination Host Unreachable
From 10.1.10.101 icmp_seq=2 Destination Host Unreachable
From 10.1.10.101 icmp_seq=3 Destination Host Unreachable

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2045ms
PING 10.1.30.103 (10.1.30.103) 56(84) bytes of data.
From 10.1.10.101 icmp_seq=1 Destination Host Unreachable
From 10.1.10.101 icmp_seq=2 Destination Host Unreachable
From 10.1.10.101 icmp_seq=3 Destination Host Unreachable

--- 10.1.30.103 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2046ms
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
From 10.1.10.101 icmp_seq=1 Destination Host Unreachable
From 10.1.10.101 icmp_seq=2 Destination Host Unreachable
From 10.1.10.101 icmp_seq=3 Destination Host Unreachable

--- 10.1.20.105 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2046ms
PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
From 10.1.10.101 icmp_seq=1 Destination Host Unreachable
From 10.1.10.101 icmp_seq=2 Destination Host Unreachable
From 10.1.10.101 icmp_seq=3 Destination Host Unreachable

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2046ms
```

<!-- AIR:page -->

### Switches Configuration 

Although Cumulus Linux 5.10.0 uses NVUE `configuration` commands, still not all `show` commands were implemented. Thus, as for now, to verify switch configuration, present states and get information, you can use the old NCLU `show` commands. In future Cumulus releases, NCLU `show` commands will no longer be available and will be replaced with the new NVUE commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01` as a reference. 

Login to `leaf01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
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
Last login: Thu Sep 21 09:16:45 2023 from 192.168.200.1

cumulus@leaf01:mgmt:~$
```

Check switch `applied` configuration (running-config):
```bash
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
                '10': {}
            '20':
              vni:
                '20': {}
            '30':
              vni:
                '30': {}
    evpn:
      enable: on
    interface:
      bond1:
        bond:
          member:
            swp1: {}
          mlag:
            id: 1
        bridge:
          domain:
            br_default:
              access: 10
      bond1-3:
        bond:
          lacp-bypass: on
          mlag:
            enable: on
          mode: lacp
        bridge:
          domain:
            br_default:
              stp:
                admin-edge: on
                auto-edge: on
                bpdu-guard: on
        link:
          mtu: 9216
        type: bond
      bond2:
        bond:
          member:
            swp2: {}
          mlag:
            id: 2
        bridge:
          domain:
            br_default:
              access: 20
      bond3:
        bond:
          member:
            swp3: {}
          mlag:
            id: 3
        bridge:
          domain:
            br_default:
              access: 30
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
        type: loopback
      peerlink:
        bond:
          member:
            swp49: {}
            swp50: {}
        bridge:
          domain:
            br_default: {}
        type: peerlink
      peerlink.4094:
        base-interface: peerlink
        type: sub
        vlan: 4094
      swp51-54:
        link:
          state:
            up: {}
        type: swp
    mlag:
      backup:
        10.10.10.2: {}
      enable: on
      init-delay: 10
      mac-address: 44:38:39:BE:EF:AA
      peer-ip: linklocal
      priority: 1000
    nve:
      vxlan:
        arp-nd-suppress: on
        enable: on
        mlag:
          shared-address: 10.0.1.12
        source:
          address: 10.10.10.1
    router:
      bgp:
        enable: on
        graceful-restart:
          mode: helper-only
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
              peerlink.4094:
                peer-group: underlay
                type: unnumbered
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
      mgmt:
        router:
          static:
            0.0.0.0/0:
              address-family: ipv4-unicast
              via:
                192.168.200.1:
                  type: ipv4-address
```
You can also check the exact CLI commands set into the system by using the `nv config show -o commands` command:
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands
nv set bridge domain br_default type vlan-aware
nv set bridge domain br_default vlan 10 vni 10
nv set bridge domain br_default vlan 20 vni 20
nv set bridge domain br_default vlan 30 vni 30
nv set evpn enable on
nv set interface bond1 bond member swp1
nv set interface bond1 bond mlag id 1
nv set interface bond1 bridge domain br_default access 10
nv set interface bond1-3 bond lacp-bypass on
nv set interface bond1-3 bond mlag enable on
nv set interface bond1-3 bond mode lacp
nv set interface bond1-3 bridge domain br_default stp admin-edge on
nv set interface bond1-3 bridge domain br_default stp auto-edge on
nv set interface bond1-3 bridge domain br_default stp bpdu-guard on
nv set interface bond1-3 link mtu 9216
nv set interface bond1-3 type bond
nv set interface bond2 bond member swp2
nv set interface bond2 bond mlag id 2
nv set interface bond2 bridge domain br_default access 20
nv set interface bond3 bond member swp3
nv set interface bond3 bond mlag id 3
nv set interface bond3 bridge domain br_default access 30
nv set interface eth0 ip address 192.168.200.6/24
nv set interface eth0 ip vrf mgmt
nv set interface eth0 type eth
nv set interface lo ip address 10.10.10.1/32
nv set interface lo type loopback
nv set interface peerlink bond member swp49
nv set interface peerlink bond member swp50
nv set interface peerlink bridge domain br_default
nv set interface peerlink type peerlink
nv set interface peerlink.4094 base-interface peerlink
nv set interface peerlink.4094 type sub
nv set interface peerlink.4094 vlan 4094
nv set interface swp51-54 link state up
nv set interface swp51-54 type swp
nv set mlag backup 10.10.10.2
nv set mlag enable on
nv set mlag init-delay 10
nv set mlag mac-address 44:38:39:BE:EF:AA
nv set mlag peer-ip linklocal
nv set mlag priority 1000
nv set nve vxlan arp-nd-suppress on
nv set nve vxlan enable on
nv set nve vxlan mlag shared-address 10.0.1.12
nv set nve vxlan source address 10.10.10.1
nv set router bgp enable on
nv set router bgp graceful-restart mode helper-only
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
nv set vrf default router bgp address-family ipv4-unicast enable on
nv set vrf default router bgp address-family ipv4-unicast redistribute connected enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp autonomous-system 65101
nv set vrf default router bgp enable on
nv set vrf default router bgp neighbor peerlink.4094 peer-group underlay
nv set vrf default router bgp neighbor peerlink.4094 type unnumbered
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
nv set vrf mgmt router static 0.0.0.0/0 address-family ipv4-unicast
nv set vrf mgmt router static 0.0.0.0/0 via 192.168.200.1 type ipv4-address
```

To view the startup-configuration, you can print the `startup.yaml` file by `cat /etc/nvue.d/startup.yaml`.

**Note:** NVUE is a declarative CLI that allows you to handle switch configuration as a regular Git repository. It uses a Git-based configuration engine to enable commit, revert, branch, stash and diff behaviors. Check out the [Configuration Management Commands](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/#configuration-management-commands) for more information.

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
    vlan-vni-offset     : -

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
```

Verify MLAG operational state:
```bash
cumulus@leaf01:mgmt:~$ nv show mlag
                operational                applied
--------------  -------------------------  -----------------
enable          on                         on
debug           off                        off
init-delay      10                         10
mac-address     44:38:39:be:ef:aa          44:38:39:BE:EF:AA
peer-ip         fe80::4ab0:2dff:fe91:2bc5  linklocal
priority        1000                       1000
[backup]        10.10.10.2                 10.10.10.2
anycast-ip      10.0.1.12
backup-active   True
backup-reason
local-id        48:b0:2d:0c:bc:9b
local-role      primary
peer-alive      True
peer-id         48:b0:2d:91:2b:c5
peer-interface  peerlink.4094
peer-priority   32768
peer-role       secondary
```
Verify MLAG interfaces state:
```bash
cumulus@leaf01:mgmt:~$ clagctl
The peer is alive
     Our Priority, ID, and Role: 1000 48:b0:2d:3e:91:89 primary
    Peer Priority, ID, and Role: 32768 48:b0:2d:05:cf:92 secondary
          Peer Interface and IP: peerlink.4094 fe80::4ab0:2dff:fe05:cf92 (linklocal)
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

Verify that no configuration conflicts exist between the two MLAG peers:
```bash
cumulus@leaf01:mgmt:~$ nv show mlag consistency-checker global
Parameter               LocalValue                 PeerValue                  Conflict  Summary
----------------------  -------------------------  -------------------------  --------  -------
anycast-ip              10.0.1.12                  10.0.1.12                  -
bridge-priority         32768                      32768                      -
bridge-stp              on                         on                         -
bridge-type             vlan-aware                 vlan-aware                 -
clag-pkg-version        1.6.0-cl5.10.0u15           1.6.0-cl5.10.0u15           -
clag-protocol-version   1.6.1                      1.6.1                      -
peer-ip                 fe80::4ab0:2dff:fe91:2bc5  fe80::4ab0:2dff:fe91:2bc5  -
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
bond1      bridge-learning   yes                yes                -
           clag-id           1                  1                  -
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -
           lacp-partner-mac  48:b0:2d:4f:f8:39  48:b0:2d:4f:f8:39  -
           master            br_default         NOT-SYNCED         -
           mtu               9216               9216               -
           native-vlan       10                 10                 -
           vlan-id           10                 10                 -
bond2      bridge-learning   yes                yes                -
           clag-id           2                  2                  -
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -
           lacp-partner-mac  48:b0:2d:4f:dc:20  48:b0:2d:4f:dc:20  -
           master            br_default         NOT-SYNCED         -
           mtu               9216               9216               -
           native-vlan       20                 20                 -
           vlan-id           20                 20                 -
bond3      bridge-learning   yes                yes                -
           clag-id           3                  3                  -
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -
           lacp-partner-mac  48:b0:2d:80:66:a3  48:b0:2d:80:66:a3  -
           master            br_default         NOT-SYNCED         -
           mtu               9216               9216               -
           native-vlan       30                 30                 -
           vlan-id           30                 30                 -
vxlan48    master            br_default         NOT-SYNCED         -
           vlan              10, 20, 30         10, 20, 30         -
           vni               10, 20, 30         10, 20, 30         -
           vxlan-intf        vxlan48            vxlan48            -
```

On any MLAG configuration change, Cumulus Linux automatically validates the corresponding parameters on both MLAG peers and takes action based on the type of conflict it sees. For every conflict, the `/var/log/clagd.log` file records a log message. For more information about MLAG consistency-checker and other MLAG validations, check out the [MLAG Troubleshooting](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#troubleshooting) section in Cumulus Linux documentation.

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
  shared-address          10.0.1.12    10.0.1.12
source
  address                 10.10.10.1   10.10.10.1
```

Verify BGP peerings (IPv4):
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip bgp summary'

IPv4 Unicast Summary (VRF default):
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 59
RIB entries 25, using 4800 bytes of memory
Peers 5, using 99 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       849       843        0    0    0 00:30:44           12       13 N/A
spine01(swp51)        4      65100       854       839        0    0    0 00:30:45            9       13 N/A
spine02(swp52)        4      65100       839       845        0    0    0 00:30:42            9       13 N/A
spine03(swp53)        4      65100       843       854        0    0    0 00:30:44            8       13 N/A
spine04(swp54)        4      65100       841       844        0    0    0 00:30:43            9       13 N/A

Total number of neighbors 5
```

Verify EVPN VNI entries (use per VNI command):
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10
                   operational  applied
-----------------  -----------  -------
route-advertise
  default-gateway  off
  svi-ip           off
[remote-vtep]      10.0.1.34
[remote-vtep]      10.0.1.255
bridge-domain      br_default
host-count         0
local-vtep         10.0.1.12
mac-count          6
remote-vtep-count  2
tenant-vrf         default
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
[remote-vtep]      10.0.1.34
[remote-vtep]      10.0.1.255
bridge-domain      br_default
host-count         0
local-vtep         10.0.1.12
mac-count          6
remote-vtep-count  2
tenant-vrf         default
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
[remote-vtep]      10.0.1.34
[remote-vtep]      10.0.1.255
bridge-domain      br_default
host-count         0
local-vtep         10.0.1.12
mac-count          6
remote-vtep-count  2
tenant-vrf         default
vlan               30
vxlan-interface    vxlan48
```

Or using the NCLU commands:
```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni

NumMacs - Number of MACs (local and remote) known for this VNI, NumArps - Number
of ARPs (IPv4 and IPv6, local and remote) known for this VNI
, NumRemVteps - Number of Remote Vteps

VNI  NumMacs  NumArps  NumRemVteps  TenantVrf
---  -------  -------  -----------  ---------
10   5        0        2            default
20   4        0        2            default
30   6        0        2            default                                         

cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn vni'
Advertise Gateway Macip: Disabled
Advertise SVI Macip: Disabled
Advertise All VNI flag: Enabled
BUM flooding: Head-end replication
VXLAN flooding: Enabled
Number of L2 VNIs: 3
Number of L3 VNIs: 0
Flags: * - Kernel
  VNI        Type RD                    Import RT                 Export RT                 MAC-VRF Site-of-Origin Tenant VRF
* 20         L2   10.10.10.1:2          65101:20                  65101:20 default
* 30         L2   10.10.10.1:3          65101:30                  65101:30 default
* 10         L2   10.10.10.1:4          65101:10                  65101:10 default
```


Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  age  bridge-domain  entry-type    interface   last-update  MAC address        remote-dst  src-vni  vlan
--------  ---  -------------  ------------  ----------  -----------  -----------------  ----------  -------  ----
1         972  br_default     permanent     peerlink    972          48:b0:2d:0c:bc:9b                       1
2         972  br_default     permanent     peerlink    972          48:b0:2d:0c:bc:9b
3         15   br_default                   bond1       837          4a:b0:2d:4f:f8:39                       10
4         1    br_default                   bond1       844          4a:b0:2d:d3:83:08                       10
5         15   br_default                   bond1       857          48:b0:2d:4f:f8:39                       10
6         972  br_default     permanent     bond1       972          48:b0:2d:ee:ba:44
7         15   br_default                   bond3       837          4a:b0:2d:80:66:a3                       30
8         1    br_default                   bond3       844          4a:b0:2d:77:96:0e                       30
9         327  br_default                   bond3       856          48:b0:2d:80:66:a3                       30
10        972  br_default     permanent     bond3       972          48:b0:2d:91:ad:38
11        830  br_default     extern_learn  vxlan48     830          48:b0:2d:3c:56:53                       30
12        837  br_default     extern_learn  vxlan48     837          4a:b0:2d:29:8f:80                       10
13        837  br_default     extern_learn  vxlan48     837          4a:b0:2d:f2:cb:de                       20
14        837  br_default     extern_learn  vxlan48     837          4a:b0:2d:3c:56:53                       30
15        842  br_default     extern_learn  vxlan48     842          4a:b0:2d:e7:32:46                       10
16        842  br_default     extern_learn  vxlan48     842          4a:b0:2d:fc:5d:5b                       30
17        842  br_default     extern_learn  vxlan48     842          4a:b0:2d:8d:85:a6                       20
18        858  br_default     extern_learn  vxlan48     858          48:b0:2d:29:8f:80                       10
19        858  br_default     extern_learn  vxlan48     858          48:b0:2d:f2:cb:de                       20
20        972  br_default     permanent     vxlan48     972          c2:fb:ff:48:b4:57
21        842                 extern_learn  vxlan48     842          4a:b0:2d:8d:85:a6  10.0.1.34   20
22        959                 permanent     vxlan48     959          00:00:00:00:00:00  10.0.1.34   10
23        959                 permanent     vxlan48     959          00:00:00:00:00:00  10.0.1.255  10
24        837                 extern_learn  vxlan48     837          4a:b0:2d:f2:cb:de  10.0.1.34   20
25        858                 extern_learn  vxlan48     858          48:b0:2d:f2:cb:de  10.0.1.34   20
26        842                 extern_learn  vxlan48     842          4a:b0:2d:fc:5d:5b  10.0.1.34   30
27        842                 extern_learn  vxlan48     842          4a:b0:2d:e7:32:46  10.0.1.34   10
28        959                 permanent     vxlan48     959          00:00:00:00:00:00  10.0.1.34   20
29        959                 permanent     vxlan48     959          00:00:00:00:00:00  10.0.1.255  20
30        959                 permanent     vxlan48     327          00:00:00:00:00:00  10.0.1.34   30
31        959                 permanent     vxlan48     327          00:00:00:00:00:00  10.0.1.255  30
32        837                 extern_learn  vxlan48     837          4a:b0:2d:29:8f:80  10.0.1.34   10
33        858                 extern_learn  vxlan48     858          48:b0:2d:29:8f:80  10.0.1.34   10
34        830                 extern_learn  vxlan48     830          48:b0:2d:3c:56:53  10.0.1.34   30
35        837                 extern_learn  vxlan48     837          4a:b0:2d:3c:56:53  10.0.1.34   30
36        15   br_default                   bond2       837          4a:b0:2d:4f:dc:20                       20
37        1    br_default                   bond2       844          4a:b0:2d:ef:bb:72                       20
38        15   br_default                   bond2       856          48:b0:2d:4f:dc:20                       20
39        972  br_default     permanent     bond2       972          48:b0:2d:bd:a0:40
40        972  br_default     permanent     br_default  972          44:38:39:22:01:0b                       1
41        972  br_default     permanent     br_default  972          44:38:39:22:01:0b
```

Verify all underlay routes and VTEP IPs are learned over the default VRF:
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show ip bgp vrf default ipv4'
BGP table version is 59, local router ID is 10.10.10.1, vrf id 0
Default local pref 100, local AS 65101
Status codes:  s suppressed, d damped, h history, u unsorted, * valid, > best, = multipath,
               i internal, r RIB-failure, S Stale, R Removed
Nexthop codes: @NNN nexthop's vrf id, < announce-nh-self
Origin codes:  i - IGP, e - EGP, ? - incomplete
RPKI validation codes: V valid, I invalid, N Not found

   Network          Next Hop            Metric LocPrf Weight Path
*> 10.0.1.12/32     0.0.0.0(leaf01)          0         32768 ?
*                   peerlink.4094            0             0 65102 ?
*                   swp51                                  0 65100 65102 ?
*                   swp52                                  0 65100 65102 ?
*                   swp54                                  0 65100 65102 ?
*> 10.0.1.34/32     swp51                                  0 65100 65103 ?
*=                  swp52                                  0 65100 65103 ?
*=                  swp53                                  0 65100 65103 ?
*=                  swp54                                  0 65100 65103 ?
*                   peerlink.4094                          0 65102 65100 65103 ?
*> 10.0.1.255/32    swp51                                  0 65100 65163 ?
*=                  swp52                                  0 65100 65163 ?
*=                  swp53                                  0 65100 65163 ?
*=                  swp54                                  0 65100 65163 ?
*                   peerlink.4094                          0 65102 65100 65163 ?
*> 10.10.10.1/32    0.0.0.0(leaf01)          0         32768 ?
*> 10.10.10.2/32    peerlink.4094            0             0 65102 ?
*                   swp51                                  0 65100 65102 ?
*                   swp52                                  0 65100 65102 ?
*                   swp53                                  0 65100 65102 ?
*                   swp54                                  0 65100 65102 ?
*> 10.10.10.3/32    swp51                                  0 65100 65103 ?
*=                  swp52                                  0 65100 65103 ?
*=                  swp53                                  0 65100 65103 ?
*=                  swp54                                  0 65100 65103 ?
*                   peerlink.4094                          0 65102 65100 65103 ?
*> 10.10.10.4/32    swp54                                  0 65100 65104 ?
*=                  swp51                                  0 65100 65104 ?
*=                  swp52                                  0 65100 65104 ?
*=                  swp53                                  0 65100 65104 ?
*                   peerlink.4094                          0 65102 65100 65104 ?
*> 10.10.10.63/32   swp53                                  0 65100 65163 ?
*=                  swp51                                  0 65100 65163 ?
*=                  swp52                                  0 65100 65163 ?
*=                  swp54                                  0 65100 65163 ?
*                   peerlink.4094                          0 65102 65100 65163 ?
*> 10.10.10.64/32   swp51                                  0 65100 65164 ?
*=                  swp52                                  0 65100 65164 ?
*=                  swp53                                  0 65100 65164 ?
*=                  swp54                                  0 65100 65164 ?
*                   peerlink.4094                          0 65102 65100 65164 ?
*> 10.10.10.101/32  swp51                    0             0 65100 ?
*                   peerlink.4094                          0 65102 65100 ?
*> 10.10.10.102/32  swp52                    0             0 65100 ?
*                   peerlink.4094                          0 65102 65100 ?
*> 10.10.10.103/32  swp53                    0             0 65100 ?
*                   peerlink.4094                          0 65102 65100 ?
*> 10.10.10.104/32  swp54                    0             0 65100 ?
*                   peerlink.4094                          0 65102 65100 ?

Displayed  13 routes and 49 total paths
...
```

Verify that the MAC address of the remote server is being populated into EVPN (only VNI 10 is shown for reference):

**Note:** The MAC addresses could be different in your simulation. Choose one of the remote MACs for the EVPN routes in the next command. In our example we used `4a:b0:2d:9c:a0:18`.

```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10 mac

LocMobSeq - local mobility sequence, RemMobSeq - remote mobility sequence,
RemoteVtep - Remote Vtep address, Esi - Remote Esi

MAC address        Type    State  LocMobSeq  RemMobSeq  Interface  RemoteVtep  Esi
-----------------  ------  -----  ---------  ---------  ---------  ----------  ---
4a:b0:2d:9c:a0:18  remote         0          0                     10.0.1.34
4a:b0:2d:78:9b:20  local          0          0          bond1
4a:b0:2d:aa:86:27  local          0          0          bond1
4a:b0:2d:b7:d0:20  remote         0          0                     10.0.1.34
48:b0:2d:9c:a0:18  remote         0          0                     10.0.1.34
48:b0:2d:78:9b:20  local          0          0          bond1
cumulus@leaf01:mgmt:~$
```
```bash
cumulus@leaf01:mgmt:~$ sudo vtysh -c 'show bgp l2vpn evpn route type 2' | grep 4a:b0:2d:9c:a0:18
*> [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.3:4
*> [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:9c:a0:18] RD 10.10.10.4:4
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
iso.3.6.1.2.1.1.3.0 = Timeticks: (1777064) 4:56:10.64
iso.3.6.1.2.1.1.4.0 = STRING: "root"
iso.3.6.1.2.1.1.5.0 = STRING: "leaf01"
iso.3.6.1.2.1.1.6.0 = STRING: "Unknown"
iso.3.6.1.2.1.1.7.0 = INTEGER: 72
iso.3.6.1.2.1.1.8.0 = Timeticks: (4) 0:00:00.04
iso.3.6.1.2.1.1.9.1.2.1 = OID: iso.3.6.1.6.3.10.3.1.1
iso.3.6.1.2.1.1.9.1.2.2 = OID: iso.3.6.1.6.3.11.3.1.1
...
```
Check out all Cumulus-supported [MIBs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Supported-MIBs/).

You can use MIB names instead of OIDs, which greatly improves the readability of the snmpd.conf file. You enable this by installing the `snmp-mibs-downloader`, which downloads SNMP MIBs to the switch before enabling traps. Check out the [MIB to OID Translation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-510/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP-Traps/#enable-mib-to-oid-translation) tool for more information.

### Syslog

Check that the switches send Syslog messages to the Syslog server (`oob-mgmt-server`):
```bash
ubuntu@oob-mgmt-server:~$ sudo cat /var/log/syslog | grep 192.168.200.6
Sep 21 09:05:04 oob-mgmt-server dhcpd[2590]: DHCPOFFER on 192.168.200.6 to 44:38:39:22:01:01 via eth1
Sep 21 09:05:04 oob-mgmt-server dhcpd[2590]: DHCPREQUEST for 192.168.200.6 (192.168.200.1) from 44:38:39:22:01:01 via eth1
Sep 21 09:05:04 oob-mgmt-server dhcpd[2590]: DHCPACK on 192.168.200.6 to 44:38:39:22:01:01 via eth1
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
cumulus@leaf01:mgmt:~$  netq check mlag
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
cumulus@leaf01:mgmt:~$  netq check 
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
```bash
cumulus@leaf01:mgmt:~$  netq trace 10.1.10.101 from 10.1.10.104 detail
Number of Paths: 8
Number of Paths with Errors: 0
Number of Paths with Warnings: 8
  Path: 1 Underlay mtu 9216 at leaf04:swp54 not enough encap headroom
  Path: 2 Underlay mtu 9216 at leaf04:swp53 not enough encap headroom
  Path: 3 Underlay mtu 9216 at leaf04:swp52 not enough encap headroom
  Path: 4 Underlay mtu 9216 at leaf04:swp51 not enough encap headroom
  Path: 5 Underlay mtu 9216 at leaf03:swp54 not enough encap headroom
  Path: 6 Underlay mtu 9216 at leaf03:swp53 not enough encap headroom
  Path: 7 Underlay mtu 9216 at leaf03:swp52 not enough encap headroom
  Path: 8 Underlay mtu 9216 at leaf03:swp51 not enough encap headroom
Path MTU: 9216

Id  Hop Hostname        InPort          InVlan InTunnel              InRtrIf         InVRF           OutRtrIf        OutVRF          OutTunnel             OutPort         OutVlan
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
1   1   server04                                                                                     uplink          default                               eth2
    2   leaf04          swp1            10                                                                                           vni: 10               swp54
    3   spine04         swp4                                         swp4            default         swp2            default                               swp2
    4   leaf02          swp54                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
2   1   server04                                                                                     uplink          default                               eth2
    2   leaf04          swp1            10                                                                                           vni: 10               swp53
    3   spine03         swp4                                         swp4            default         swp2            default                               swp2
    4   leaf02          swp53                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
3   1   server04                                                                                     uplink          default                               eth2
    2   leaf04          swp1            10                                                                                           vni: 10               swp52
    3   spine02         swp4                                         swp4            default         swp2            default                               swp2
    4   leaf02          swp52                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
4   1   server04                                                                                     uplink          default                               eth2
    2   leaf04          swp1            10                                                                                           vni: 10               swp51
    3   spine01         swp4                                         swp4            default         swp2            default                               swp2
    4   leaf02          swp51                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
5   1   server04                                                                                     uplink          default                               eth1
    2   leaf03          swp1            10                                                                                           vni: 10               swp54
    3   spine04         swp3                                         swp3            default         swp2            default                               swp2
    4   leaf02          swp54                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
6   1   server04                                                                                     uplink          default                               eth1
    2   leaf03          swp1            10                                                                                           vni: 10               swp53
    3   spine03         swp3                                         swp3            default         swp2            default                               swp2
    4   leaf02          swp53                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
7   1   server04                                                                                     uplink          default                               eth1
    2   leaf03          swp1            10                                                                                           vni: 10               swp52
    3   spine02         swp3                                         swp3            default         swp2            default                               swp2
    4   leaf02          swp52                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
8   1   server04                                                                                     uplink          default                               eth1
    2   leaf03          swp1            10                                                                                           vni: 10               swp51
    3   spine01         swp3                                         swp3            default         swp2            default                               swp2
    4   leaf02          swp51                  vni: 10                                                                                                     swp1            10
    5   server01        uplink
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
cumulus@leaf01:mgmt:~$ netq show vxlan

Matching vxlan records:
Hostname          VNI        Protocol     VTEP IP          VLAN   Replication List                    Last Changed
----------------- ---------- ------------ ---------------- ------ ----------------------------------- -------------------------
border01          10         EVPN         10.0.1.255       10     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:22:38 2023
                                                                  10.0.1.34(leaf04, leaf03)
border01          20         EVPN         10.0.1.255       20     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:22:38 2023
                                                                  10.0.1.34(leaf04, leaf03)
border01          30         EVPN                          30     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:22:38 2023
                                                                  10.0.1.34(leaf04, leaf03)
border02          10         EVPN         10.0.1.255       10     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:22:26 2023
                                                                  10.0.1.34(leaf04, leaf03)
border02          20         EVPN         10.0.1.255       20     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:22:26 2023
                                                                  10.0.1.34(leaf04, leaf03)
border02          30         EVPN                          30     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:22:26 2023
                                                                  10.0.1.34(leaf04, leaf03)
leaf01            10         EVPN         10.0.1.12        10     10.0.1.34(leaf04, leaf03),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf01            20         EVPN         10.0.1.12        20     10.0.1.34(leaf04, leaf03),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf01            30         EVPN         10.0.1.12        30     10.0.1.34(leaf04, leaf03),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf02            10         EVPN         10.0.1.12        10     10.0.1.34(leaf04, leaf03),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf02            20         EVPN         10.0.1.12        20     10.0.1.34(leaf04, leaf03),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf02            30         EVPN         10.0.1.12        30     10.0.1.34(leaf04, leaf03),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf03            10         EVPN         10.0.1.34        10     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:21:40 2023
                                                                  10.0.1.255(border01, border02)
leaf03            20         EVPN         10.0.1.34        20     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf03            30         EVPN         10.0.1.34        30     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf04            10         EVPN         10.0.1.34        10     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf04            20         EVPN         10.0.1.34        20     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
leaf04            30         EVPN         10.0.1.34        30     10.0.1.12(leaf02, leaf01),          Wed Mar 22 10:21:39 2023
                                                                  10.0.1.255(border01, border02)
```

<!-- AIR:page -->


## Automation

In case you want to make configueration changes or re-apply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook (fully/specific roles) stored on the `oob-mgmt-server`. 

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
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible pod1 -i inventories/evpn_l2only/hosts -m ping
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
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_l2only/hosts
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in the `config/` folder of the inventory 
```bash
ubuntu@oob-mgmt-server:~/Cumulus-Linux-demo$ cd inventories/evpn_l2only/config
```

<!-- AIR:tour -->
?cache=8