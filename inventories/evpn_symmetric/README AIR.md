<!-- AIR:tour -->

# Distributed VXLAN Routing with EVPN Symmetric ControI Plane

This environment demostrated a best-practice configurations for deploying distributed inter-VLAN routing using EVPN symmetric model. In this demo, we use the [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration to present EVPN fabric with MLAG L2 redundancy on the ToR switches.

## Features and Services

This demo includes the following features and services:

 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) L2 server redundancy 
 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundacy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-50/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [Distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service
 * [TACACS+ Client](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/Authentication-Authorization-and-Accounting/TACACS/)



<!-- AIR:page -->

## Demo Topology Information 

### Devices

The topology consist of 8 switches running Cumulus Linux 5.1 and Ubuntu servers.

| __Leaf__ | __Spine__ | __Server__ | 
| -------- | --------- | ---------- |
| leaf01   | spine01   | server01   |
| leaf02   | spine02   | server02   |
| leaf02   | spine03   | server03   |
| leaf04   | spine04   | server04   |
|          |           | server05   |
|          |           | server06   |

<!-- AIR:page -->

### IPAM

__Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__ |
| --------- | ------------- | ------- | -------- | ---------------|
| server01  | uplink        | RED     | 10       | 10.1.10.101/24 |
| server02  | uplink        | RED     | 20       | 10.1.20.102/24 |
| server03  | uplink        | BLUE    | 30       | 10.1.30.103/24 |
| server04  | uplink        | RED     | 10       | 10.1.10.104/24 |
| server05  | uplink        | RED     | 20       | 10.1.20.105/24 |
| server06  | uplink        | BLUE    | 30       | 10.1.30.106/24 |
| leaf01    | vlan10        | RED     | 10       | 10.1.10.2/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.2/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.2/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            |         |          | 10.10.10.1/32  |
| leaf02    | vlan10        | RED     | 10       | 10.1.10.3/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.3/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.3/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            |         |          | 10.10.10.2/32  |
| leaf03    | vlan10        | RED     | 10       | 10.1.10.4/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.4/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.4/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            |         |          | 10.10.10.3/32  |
| leaf04    | vlan10        | RED     | 10       | 10.1.10.5/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.5/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.5/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            |         |          | 10.10.10.4/32  |
| spine01   | lo            |         |          | 10.10.10.101/32|
| spine02   | lo            |         |          | 10.10.10.102/32|
| spine03   | lo            |         |          | 10.10.10.103/32|
| spine04   | lo            |         |          | 10.10.10.104/32|

Servers are configured for access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.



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

Default servers credentials are:  
 - Username: ***ubuntu***
 - Password: ***nvidia*** 

```bash
ubuntu@oob-mgmt-server:~$ ssh server01
```
Login to the switches using `cumulus` username - `ssh cumulus@<hostname>`. To ease the access, `cumulus` username was set to passwordless authentication. 

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
```


<!-- AIR:page -->

## Traffic generation

All servers were pre-installed with `iperf` traffic generator to create TCP and UDP flows between servers. In addition, bash scripts were put on each server for easier traffic generation.

From `server01` generate TCP traffic to `server05` on  VRF `RED` by executing the pre-defined `tcp_to_server05.sh` script
```bash

```
From `server02` generate UDP traffic to `server04` on VRF `RED` by executing the pre-defined `udp_to_server04.sh` script
```bash

```
From `server03` generate TCP traffic to `server06` on VRF `BLUE` by executing the pre-defined `tcp_to_server06.sh` script
```bash

```

**Note:** As `server01`, `server02`, `server04`, `server05` are in VRF `RED` and `server03`, `server06` are in VRF `BLUE`, they cannot communicate unless some kind of VRF leaking technology used. Thus, servers connectivity works only within the same VRF.

## NetQ

Open NetQ and create flow analysis job to match the generated traffic.

Set the following for `server01` to `server05` traffic:

***Aaplication Parameters:***
 - Source IP: *10.1.10.101*
 - Destination IP: *10.1.20.105* 
 - Source Port: *None*
 - Destination Port: 11155
 - Protocol: *TCP*
 - VRF: *RED*

***Monitor Settings:***
 - Name: *srv1_srv5_tcp*
 - Lifetime in minutes: *10*
 - When: *Run now*
 - Bi-directional sampling: *Yes*
 - Sampling rate: *Low*

Set the following for `server02` to `server04` traffic:

***Aaplication Parameters:***
 - Source IP: *10.1.20.102*
 - Destination IP: *10.1.10.104* 
 - Source Port: *None*
 - Destination Port: 22244
 - Protocol: *UDP*
 - VRF: *RED*

***Monitor Settings:***
 - Name: *srv2_srv4_udp*
 - Lifetime in minutes: *10*
 - When: *Run now*
 - Bi-directional sampling: *No*
 - Sampling rate: *Low*

 Set the following for `server03` to `server06` traffic:

***Aaplication Parameters:***
 - Source IP: *10.1.30.103*
 - Destination IP: *10.1.30.106* 
 - Source Port: *None*
 - Destination Port: 33366
 - Protocol: *TCP*
 - VRF: *BLUE*

***Monitor Settings:***
 - Name: *srv3_srv6_tcp*
 - Lifetime in minutes: *10*
 - When: *Run now*
 - Bi-directional sampling: *Yes*
 - Sampling rate: *Low*





## Connectivity and Configuration Validation 

### Server to Server Connectivity

Log into `server01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server01
ubuntu@server01's password:
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-166-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Sun May 22 13:14:05 UTC 2022

  System load:  0.04              Processes:             93
  Usage of /:   24.4% of 9.29GB   Users logged in:       0
  Memory usage: 44%               IP address for eth0:   192.168.200.10
  Swap usage:   0%                IP address for uplink: 10.1.10.101

17 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

New release '20.04.4 LTS' available.
Run 'do-release-upgrade' to upgrade to it.

*** System restart required ***
#########################################################
#      You are successfully logged in to: server01      #
#########################################################
Last login: Sun May 22 12:39:42 2022 from 192.168.200.1
ubuntu@server01:~$
```

Check `server04` reachability to validate L2 intra-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ ping 10.1.10.104 -c 3
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=1.69 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=1.47 ms
64 bytes from 10.1.10.104: icmp_seq=3 ttl=64 time=1.74 ms

--- 10.1.10.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.470/1.635/1.742/0.123 ms
```

Check `server02` and `server05` reachability to validate L3 inter-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ for srv in {20.102,20.105} ; do ping 10.1.${srv} -c 3; done
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=0.732 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=0.696 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=0.741 ms

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2025ms
rtt min/avg/max/mdev = 0.696/0.723/0.741/0.019 ms
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
64 bytes from 10.1.20.105: icmp_seq=1 ttl=62 time=1.45 ms
64 bytes from 10.1.20.105: icmp_seq=2 ttl=62 time=1.49 ms
64 bytes from 10.1.20.105: icmp_seq=3 ttl=62 time=1.37 ms

--- 10.1.20.105 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.374/1.441/1.495/0.050 ms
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
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-166-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Sun May 22 13:37:11 UTC 2022

  System load:  0.08              Processes:             94
  Usage of /:   24.4% of 9.29GB   Users logged in:       0
  Memory usage: 44%               IP address for eth0:   192.168.200.12
  Swap usage:   0%                IP address for uplink: 10.1.30.103

17 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

New release '20.04.4 LTS' available.
Run 'do-release-upgrade' to upgrade to it.

*** System restart required ***
#########################################################
#      You are successfully logged in to: server03      #
#########################################################
Last login: Sun May 22 13:37:08 2022 from 192.168.200.1

ubuntu@server03:~$ ping 10.1.30.106 -c 3
PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
64 bytes from 10.1.30.106: icmp_seq=1 ttl=64 time=1.56 ms
64 bytes from 10.1.30.106: icmp_seq=2 ttl=64 time=1.52 ms
64 bytes from 10.1.30.106: icmp_seq=3 ttl=64 time=1.26 ms

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.269/1.454/1.568/0.135 ms
```
<!-- AIR:page -->

### Switches Configuration 

Althought Cumulus Linux 5.1 uses NVUE `configuration` commands, it still has limited `show` commands. Thus, as for now, to verify switch configuration, present states and get information, you can use the old NCLU `show` commands. In future Cumulus releases, NCLU `show` commands will no longer be avaliable and will be replaced with the new NVUE commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01` as referance.  

Login to `leaf01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
#####################################################################################
#  Welcome to NVIDIA Cumulus VX (TM) 5.1                                            #
#  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
#  for experiencing, testing and prototyping NVIDIA Cumulus' latest technology.     #
#  For any questions or technical support, visit our community site at:             #
#  https://www.nvidia.com/en-us/support                                             #
#####################################################################################
Linux leaf01 4.19.0-cl-1-amd64 #1 SMP Debian 4.19.237-1+cl5.1.0u1 (2022-05-12) x86_64
#####################################################################################
#                     You are successfully logged in to: leaf01                     #
#####################################################################################
Last login: Sun May 22 12:36:45 2022 from 192.168.200.1
cumulus@leaf01:mgmt:~$
```

Check switch `applied` configuration (running-config):
```bash
cumulus@leaf01:mgmt:~$ nv config show 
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
      syslog:
        mgmt:
          server:
            192.168.200.1: {}
    system:
      global:
        anycast-mac: 44:38:39:BE:EF:12
      hostname: leaf01
      message:
        post-login: |-
          ##################################################################################### 
          #                     You are successfully logged in to: leaf01                     # 
          #####################################################################################
        pre-login: |-
          ##################################################################################### 
          #  Welcome to NVIDIA Cumulus VX (TM) 5.1                                            # 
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
    interface:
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
          mtu: 9000
        type: bond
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
```

Verify it's identical to the `startup.yaml` configuration (startup-config) - there should not be any diffs:
```bash
cumulus@leaf01:mgmt:~$ nv config diff applied startup 
cumulus@leaf01:mgmt:~$ 
```
To view the startup-configuration, you can print the `startup.yaml` file by `cat /etc/nvue.d/startup.yaml`.

Verify BGP peerings (IPv4 and EVPN AF):
```bash
cumulus@leaf01:mgmt:~$ net show bgp summary
show bgp ipv4 unicast summary
=============================
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 21
RIB entries 25, using 5000 bytes of memory
Peers 5, using 114 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt
leaf02(peerlink.4094) 4      65102       391       398        0    0    0 00:00:15           12       13
spine01(swp51)        4      65100       416       412        0    0    0 00:00:15            9       13
spine02(swp52)        4      65100       443       410        0    0    0 00:00:15            9       13
spine03(swp53)        4      65100       444       410        0    0    0 00:00:14            9       13
spine04(swp54)        4      65100       446       417        0    0    0 00:00:13            9       13

Total number of neighbors 5
...
...
show bgp l2vpn evpn summary
===========================
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 0
RIB entries 23, using 4600 bytes of memory
Peers 5, using 114 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt
leaf02(peerlink.4094) 4      65102       391       398        0    0    0 00:00:15           42       64
spine01(swp51)        4      65100       416       412        0    0    0 00:00:15           42       64
spine02(swp52)        4      65100       443       410        0    0    0 00:00:15           42       64
spine03(swp53)        4      65100       444       410        0    0    0 00:00:14           42       64
spine04(swp54)        4      65100       446       417        0    0    0 00:00:13           42       64

Total number of neighbors 5
```
Verify EVPN VNI entries:
```bash
cumulus@leaf01:mgmt:~$ net show evpn vni
VNI        Type VxLAN IF              # MACs   # ARPs   # Remote VTEPs  Tenant VRF
10         L2   vxlan48               8        4        1               RED
30         L2   vxlan48               8        4        1               BLUE
20         L2   vxlan48               9        4        1               RED
4001       L3   vxlan48               1        1        n/a             RED
4002       L3   vxlan48               1        1        n/a             BLUE
```
```bash
cumulus@leaf01:mgmt:~$ net show bgp evpn vni
Advertise Gateway Macip: Disabled
Advertise SVI Macip: Disabled
Advertise All VNI flag: Enabled
BUM flooding: Head-end replication
Number of L2 VNIs: 3
Number of L3 VNIs: 2
Flags: * - Kernel
  VNI        Type RD                    Import RT                 Export RT                 Tenant VRF
* 20         L2   10.10.10.1:4          65101:20                  65101:20                 RED
* 30         L2   10.10.10.1:5          65101:30                  65101:30                 BLUE
* 10         L2   10.10.10.1:6          65101:10                  65101:10                 RED
* 4001       L3   10.10.10.1:2          65101:4001                65101:4001               RED
* 4002       L3   10.10.10.1:3          65101:4002                65101:4002               BLUE
```

Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
      age  bridge-domain  entry-type  interface   last-update  mac                src-vni  vlan  vni   Summary
----  ---  -------------  ----------  ----------  -----------  -----------------  -------  ----  ----  ---------------------
+ 0   117  br_default                 bond1       466          44:38:39:00:00:2d           10
+ 1   11   br_default                 bond1       699          46:38:39:00:00:2f           10
+ 10  11   br_default                 bond3       700          46:38:39:00:00:31           30
+ 11  101  br_default                 bond3       722          46:38:39:00:00:33           30
+ 12  923  br_default     permanent   bond3       923          44:38:39:00:00:32
+ 13  240  br_default                 vxlan48     240          46:38:39:00:00:3b           20    None  remote-dst: 10.0.1.34
+ 14  240  br_default                 vxlan48     240          46:38:39:00:00:39           20    None  remote-dst: 10.0.1.34
+ 15  240  br_default                 vxlan48     240          44:38:39:00:00:39           20    None  remote-dst: 10.0.1.34
+ 16  240  br_default                 vxlan48     240          44:38:39:00:00:3b           20    None  remote-dst: 10.0.1.34
+ 17  240  br_default                 vxlan48     240          46:38:39:00:00:3f           30    None  remote-dst: 10.0.1.34
+ 18  240  br_default                 vxlan48     240          46:38:39:00:00:3d           30    None  remote-dst: 10.0.1.34
+ 19  240  br_default                 vxlan48     240          44:38:39:be:ef:34           4036  None  remote-dst: 10.0.1.34
+ 2   101  br_default                 bond1       721          46:38:39:00:00:2d           10
+ 20  240  br_default                 vxlan48     240          44:38:39:00:00:3d           30    None  remote-dst: 10.0.1.34
+ 21  240  br_default                 vxlan48     240          44:38:39:00:00:3f           30    None  remote-dst: 10.0.1.34
+ 22  240  br_default                 vxlan48     240          46:38:39:00:00:37           10    None  remote-dst: 10.0.1.34
+ 23  240  br_default                 vxlan48     240          46:38:39:00:00:35           10    None  remote-dst: 10.0.1.34
+ 24  240  br_default                 vxlan48     240          44:38:39:00:00:35           10    None  remote-dst: 10.0.1.34
+ 25  240  br_default                 vxlan48     240          44:38:39:00:00:37           10    None  remote-dst: 10.0.1.34
+ 26  923  br_default     permanent   vxlan48     923          9a:d5:f5:b2:6b:1d                 None
+ 27  240                 permanent   vxlan48     240          00:00:00:00:00:00  30             None  remote-dst: 10.0.1.34
+ 28  915  br_default     static      peerlink    16           44:38:39:00:00:0a           30
+ 29  923  br_default     permanent   peerlink    923          44:38:39:00:00:01
+ 3   923  br_default     permanent   bond1       923          44:38:39:00:00:30
+ 30                      permanent   br_default               00:00:00:00:00:10
+ 31                      permanent   br_default               00:00:00:00:00:20
+ 32                      permanent   br_default               44:38:39:be:ef:12
+ 33                      permanent   br_default               00:00:00:00:00:30
+ 34  921  br_default     permanent   br_default  921          44:38:39:00:00:0a           4036
+ 4   11   br_default                 bond2       698          46:38:39:00:00:29           20
+ 5   101  br_default                 bond2       720          46:38:39:00:00:2b           20
+ 6   91   br_default                 bond2       723          44:38:39:00:00:2b           20
+ 7   723  br_default                 bond2       723          44:38:39:00:00:29           20
+ 8   923  br_default     permanent   bond2       923          44:38:39:00:00:2a
+ 9   5    br_default                 bond3       404          44:38:39:00:00:33           30
```

Verify neighbor (ARP) entries are being learned (you can also use `arp -n` command as well):
```bash
cumulus@leaf01:mgmt:~$ ip neigh show
192.168.200.1 dev eth0 lladdr 44:38:39:00:00:66 REACHABLE
10.1.20.102 dev vlan20 lladdr 44:38:39:00:00:2b REACHABLE
10.1.30.3 dev vlan30 lladdr 44:38:39:00:00:0a PERMANENT
10.1.10.101 dev vlan10 lladdr 44:38:39:00:00:2d REACHABLE
10.1.10.3 dev vlan10 lladdr 44:38:39:00:00:0a PERMANENT
192.168.200.22 dev eth0 lladdr 44:38:39:00:00:65 STALE
10.1.30.106 dev vlan30 lladdr 44:38:39:00:00:3f extern_learn  NOARP proto zebra
10.1.10.101 dev vlan10-v0 lladdr 44:38:39:00:00:2d STALE
10.1.20.3 dev vlan20 lladdr 44:38:39:00:00:0a PERMANENT
192.168.200.250 dev eth0 lladdr 44:38:39:00:00:90 REACHABLE
169.254.0.1 dev swp53 lladdr 44:38:39:00:00:0e PERMANENT proto zebra
169.254.0.1 dev swp54 lladdr 44:38:39:00:00:10 PERMANENT proto zebra
169.254.0.1 dev swp52 lladdr 44:38:39:00:00:0c PERMANENT proto zebra
10.1.20.102 dev vlan20-v0 lladdr 44:38:39:00:00:2b STALE
169.254.0.1 dev swp51 lladdr 44:38:39:00:00:0a PERMANENT proto zebra
10.1.30.103 dev vlan30 lladdr 44:38:39:00:00:33 REACHABLE
10.0.1.34 dev vlan4036_l3 lladdr 44:38:39:be:ef:34 extern_learn  NOARP proto zebra
10.0.1.34 dev vlan4024_l3 lladdr 44:38:39:be:ef:34 extern_learn  NOARP proto zebra
10.1.20.105 dev vlan20 lladdr 44:38:39:00:00:3b extern_learn  NOARP proto zebra
10.1.10.104 dev vlan10 lladdr 44:38:39:00:00:37 extern_learn  NOARP proto zebra
10.1.30.103 dev vlan30-v0 lladdr 44:38:39:00:00:33 STALE
169.254.0.1 dev peerlink.4094 lladdr 44:38:39:00:00:02 PERMANENT proto zebra
10.0.1.34 dev vxlan48 lladdr 44:38:39:be:ef:34 extern_learn  NOARP proto zebra
...
```

Verify routes are learned over L3VNI for inter-VLAN routed peers:
```bash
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
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 00:17:28
C * 10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 00:17:15
C>* 10.1.10.0/24 is directly connected, vlan10, 00:17:15
B>* 10.1.10.104/32 [20/0] via 10.0.1.34, vlan4024_l3 onlink, weight 1, 00:06:05
C * 10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 00:17:15
C>* 10.1.20.0/24 is directly connected, vlan20, 00:17:15
B>* 10.1.20.105/32 [20/0] via 10.0.1.34, vlan4024_l3 onlink, weight 1, 00:06:05
...
```

Verify that MAC address of gateway is being populated into EVPN:
```bash
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn route
BGP table version is 58, local router ID is 10.10.10.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
EVPN type-1 prefix: [1]:[ESI]:[EthTag]:[IPlen]:[VTEP-IP]:[Frag-id]
EVPN type-2 prefix: [2]:[EthTag]:[MAClen]:[MAC]:[IPlen]:[IP]
EVPN type-3 prefix: [3]:[EthTag]:[IPlen]:[OrigIP]
EVPN type-4 prefix: [4]:[ESI]:[IPlen]:[OrigIP]
EVPN type-5 prefix: [5]:[EthTag]:[IPlen]:[IP]

   Network          Next Hop            Metric LocPrf Weight Path
                    Extended Community
Route Distinguisher: 10.10.10.1:4
...
*> [2]:[0]:[48]:[44:38:39:00:00:2b]:[32]:[10.1.20.102] RD 10.10.10.1:4
                    10.0.1.12 (leaf01)
                                                       32768 i
                    ET:8 RT:65101:20 RT:65101:4001 Rmac:44:38:39:be:ef:12
...
Route Distinguisher: 10.10.10.1:5
...
*> [2]:[0]:[48]:[44:38:39:00:00:33]:[32]:[10.1.30.103] RD 10.10.10.1:5
                    10.0.1.12 (leaf01)
                                                       32768 i
                    ET:8 RT:65101:30 RT:65101:4002 Rmac:44:38:39:be:ef:12
...
Route Distinguisher: 10.10.10.3:4
...
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine04)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine03)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine02)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine01)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.3:5
...
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine04)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine03)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine02)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine01)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (leaf02)
...
Route Distinguisher: 10.10.10.3:6
...
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine04)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine03)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine02)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine01)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.4:4
...
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine04)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine03)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine02)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine01)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.4:5
...
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine04)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine03)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine02)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine01)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.4:6
...
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine04)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine03)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine02)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine01)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
...
```

<!-- AIR:page -->

## Automation

In case you want to make configueration changes or re-apply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook (fully/specific roles) stored on the `oob-mgmt-server`. 

1. Login to the `oob-mgmt-server`
2. Enter to the `cumulus_ansible_modules` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/
```
3. Make sure you are on the `evpn_demo_nvue` branch:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git status | grep evpn_demo_nvue
On branch evpn_demo_nvue
Your branch is up to date with 'origin/evpn_demo_nvue'.
```
*In case you or on other branch, use the `git checkout` command to move the `evpn_demo_nvue` branch*
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git checkout evpn_demo_nvue
```
4. Vreify `oob-mgmt-server` still can connect to all topology devices using ansible `ping` module:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible pod1 -i inventories/evpn_symmetric/hosts -m ping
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
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in `configs/` folder of the invetory 
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ cd inventories/evpn_symmetric/configs
```

<!-- AIR:tour -->
?cache=5