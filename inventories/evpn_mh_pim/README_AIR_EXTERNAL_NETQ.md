

## NetQ
This demo contains an EVPN topology, and it is intended to connect to an extrnal NetQ in the Nvidia Lab:

Run the following script on the oob_mgmt_server. This will ssh to all the switches, download the latest netq agent and connect it to the external NetQ server:
./configure_cl_agents.sh <NetQ IP>

Below are a few NetQ CLI examples:
* Network services and protocols validation (e.g. EVPN, BGP, MLAG, NTP, etc.) 
* Network connectivity check using NetQ trace 
* Overlay network monitoring   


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
NetQ validation errors - Run the following commands on the relavent switch to create validation errors:
Validation faults:
- name: VLAN access misconfiguration on leaf01
  Switch: leaf01
  nv set interface bond1 bridge domain br_default access 20
  nv config apply

- name: FIX VLAN access misconfiguration on leaf01
  Switch: leaf01
  nv set interface bond1 bridge domain br_default access 10
  nv config apply

- name: MLAG SYSMAC misconfigured between leafs 
  Switch: leaf03
  nv set mlag mac-address 44:38:39:BE:EF:AA
  nv config apply

- name: FIX MLAG SYSMAC misconfigured between leafs 
  Switch: leaf03
  nv set mlag mac-address 44:38:39:BE:EF:BB
  nv config apply

- name: EVPN AF not enabled on spine01 
  Switch: spine01 
  nv unset vrf default router bgp peer-group underlay address-family l2vpn-evpn enable
  nv config apply

- name: FIX EVPN AF not enabled on spine01
  Switch: spine01 
  nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
  nv config apply

```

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
Show commands:

```bash
cumulus@leaf01:mgmt:~$ netq show vxlan

Matching vxlan records:
Hostname          VNI        Protocol     VTEP IP          VLAN   Replication List                    Last Changed
----------------- ---------- ------------ ---------------- ------ ----------------------------------- -------------------------
border01          10         EVPN         10.0.1.255       10     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:54 2023
                                                                  10.0.1.12(leaf02, leaf01)
border01          20         EVPN         10.0.1.255       20     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:54 2023
                                                                  10.0.1.12(leaf02, leaf01)
border01          30         EVPN         10.0.1.255       30     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:54 2023
                                                                  10.0.1.12(leaf02, leaf01)
border02          10         EVPN         10.0.1.255       10     10.0.1.12(leaf02, leaf01),          Wed Sep 20 20:55:30 2023
                                                                  10.0.1.34(leaf04, leaf03)
border02          20         EVPN         10.0.1.255       20     10.0.1.12(leaf02, leaf01),          Wed Sep 20 20:55:30 2023
                                                                  10.0.1.34(leaf04, leaf03)
border02          30         EVPN         10.0.1.255       30     10.0.1.12(leaf02, leaf01),          Wed Sep 20 20:55:30 2023
                                                                  10.0.1.34(leaf04, leaf03)
leaf01            10         EVPN         10.0.1.12        10     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:29 2023
                                                                  10.0.1.255(border01, border02)
leaf01            20         EVPN         10.0.1.12        20     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:29 2023
                                                                  10.0.1.255(border01, border02)
leaf01            30         EVPN         10.0.1.12        30     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:29 2023
                                                                  10.0.1.255(border01, border02)
leaf02            10         EVPN         10.0.1.12        10     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:27 2023
                                                                  10.0.1.255(border01, border02)
leaf02            20         EVPN         10.0.1.12        20     10.0.1.255(border01, border02),     Wed Sep 20 18:01:27 2023
                                                                  10.0.1.34(leaf04, leaf03)
leaf02            30         EVPN         10.0.1.12        30     10.0.1.34(leaf04, leaf03),          Wed Sep 20 18:01:27 2023
                                                                  10.0.1.255(border01, border02)
leaf03            10         EVPN         10.0.1.34        10     10.0.1.255(border01, border02),     Wed Sep 20 18:01:24 2023
                                                                  10.0.1.12(leaf02, leaf01)
leaf03            20         EVPN         10.0.1.34        20     10.0.1.255(border01, border02),     Wed Sep 20 18:01:24 2023
                                                                  10.0.1.12(leaf02, leaf01)
leaf03            30         EVPN         10.0.1.34        30     10.0.1.255(border01, border02),     Wed Sep 20 18:01:24 2023
                                                                  10.0.1.12(leaf02, leaf01)
leaf04            10         EVPN         10.0.1.34        10     10.0.1.255(border01, border02),     Wed Sep 20 18:01:56 2023
                                                                  10.0.1.12(leaf02, leaf01)
leaf04            20         EVPN         10.0.1.34        20     10.0.1.255(border01, border02),     Wed Sep 20 18:01:56 2023
                                                                  10.0.1.12(leaf02, leaf01)
leaf04            30         EVPN         10.0.1.34        30     10.0.1.12(leaf02, leaf01),          Wed Sep 20 18:01:56 2023
                                                                  10.0.1.255(border01, border02)
```

Network connectivity check (could take a few minutes):
```bash
cumulus@leaf01:mgmt:~$ netq trace 10.1.20.105 from 10.1.10.101 detail
Number of Paths: 32
Number of Paths with Errors: 0
Number of Paths with Warnings: 32
  Path: 1 Underlay mtu 9216 at leaf02:swp54 not enough encap headroom
  Path: 1 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 2 Underlay mtu 9216 at leaf02:swp54 not enough encap headroom
  Path: 2 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 3 Underlay mtu 9216 at leaf02:swp54 not enough encap headroom
  Path: 3 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 4 Underlay mtu 9216 at leaf02:swp54 not enough encap headroom
  Path: 4 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 5 Underlay mtu 9216 at leaf02:swp53 not enough encap headroom
  Path: 5 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 6 Underlay mtu 9216 at leaf02:swp53 not enough encap headroom
  Path: 6 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 7 Underlay mtu 9216 at leaf02:swp53 not enough encap headroom
  Path: 7 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 8 Underlay mtu 9216 at leaf02:swp53 not enough encap headroom
  Path: 8 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 9 Underlay mtu 9216 at leaf02:swp52 not enough encap headroom
  Path: 9 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 10 Underlay mtu 9216 at leaf02:swp52 not enough encap headroom
  Path: 10 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 11 Underlay mtu 9216 at leaf02:swp52 not enough encap headroom
  Path: 11 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 12 Underlay mtu 9216 at leaf02:swp52 not enough encap headroom
  Path: 12 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 13 Underlay mtu 9216 at leaf02:swp51 not enough encap headroom
  Path: 13 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 14 Underlay mtu 9216 at leaf02:swp51 not enough encap headroom
  Path: 14 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 15 Underlay mtu 9216 at leaf02:swp51 not enough encap headroom
  Path: 15 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 16 Underlay mtu 9216 at leaf02:swp51 not enough encap headroom
  Path: 16 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 17 Underlay mtu 9216 at leaf01:swp54 not enough encap headroom
  Path: 17 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 18 Underlay mtu 9216 at leaf01:swp54 not enough encap headroom
  Path: 18 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 19 Underlay mtu 9216 at leaf01:swp54 not enough encap headroom
  Path: 19 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 20 Underlay mtu 9216 at leaf01:swp54 not enough encap headroom
  Path: 20 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 21 Underlay mtu 9216 at leaf01:swp53 not enough encap headroom
  Path: 21 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 22 Underlay mtu 9216 at leaf01:swp53 not enough encap headroom
  Path: 22 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 23 Underlay mtu 9216 at leaf01:swp53 not enough encap headroom
  Path: 23 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 24 Underlay mtu 9216 at leaf01:swp53 not enough encap headroom
  Path: 24 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 25 Underlay mtu 9216 at leaf01:swp52 not enough encap headroom
  Path: 25 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 26 Underlay mtu 9216 at leaf01:swp52 not enough encap headroom
  Path: 26 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 27 Underlay mtu 9216 at leaf01:swp52 not enough encap headroom
  Path: 27 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 28 Underlay mtu 9216 at leaf01:swp52 not enough encap headroom
  Path: 28 Underlay mtu 9216 at border01:swp51 not enough encap headroom
  Path: 29 Underlay mtu 9216 at leaf01:swp51 not enough encap headroom
  Path: 29 Underlay mtu 9216 at border01:swp54 not enough encap headroom
  Path: 30 Underlay mtu 9216 at leaf01:swp51 not enough encap headroom
  Path: 30 Underlay mtu 9216 at border01:swp53 not enough encap headroom
  Path: 31 Underlay mtu 9216 at leaf01:swp51 not enough encap headroom
  Path: 31 Underlay mtu 9216 at border01:swp52 not enough encap headroom
  Path: 32 Underlay mtu 9216 at leaf01:swp51 not enough encap headroom
  Path: 32 Underlay mtu 9216 at border01:swp51 not enough encap headroom
Path MTU: 9216

Id  Hop Hostname        InPort          InVlan InTunnel              InRtrIf         InVRF           OutRtrIf        OutVRF          OutTunnel             OutPort         OutVlan
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
1   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
2   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
3   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
4   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
5   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
6   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
7   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
8   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
9   1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
10  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
11  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
12  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
13  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
14  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
15  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
16  1   server01                                                                                     uplink          default                               eth2              
    2   leaf02          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp2                                         swp2            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
17  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
18  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
19  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
20  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp54             
    3   spine04         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp54                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
21  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
22  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
23  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
24  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp53             
    3   spine03         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp53                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
25  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
26  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
27  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
28  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp52             
    3   spine02         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp52                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
29  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp54             
    5   spine04         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp54                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
30  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp53             
    5   spine03         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp53                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
31  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp52             
    5   spine02         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp52                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------
32  1   server01                                                                                     uplink          default                               eth1              
    2   leaf01          swp1            10                                                                                           vni: 10               swp51             
    3   spine01         swp1                                         swp1            default         swp5            default                               swp5              
    4   border01        swp51                  vni: 10               vlan10          default         vlan20          default         vni: 20               swp51             
    5   spine01         swp5                                         swp5            default         swp4            default                               swp4              
    6   leaf04          swp51                  vni: 20                                                                                                     swp2            20
    7   server05        uplink                                                                                                                                               
--- --- --------------- --------------- ------ --------------------- --------------- --------------- --------------- --------------- --------------------- --------------- -------

<!-- AIR:page -->



