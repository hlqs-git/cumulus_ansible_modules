<!-- AIR:tour -->

# Network Troubleshooting with NVIDIA NetQ

NVIDIA [NetQ](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/)™ is a highly scalable, modern network operations toolset that provides [monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/), troubleshooting, and [validation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/) of your Cumulus and SONiC fabrics in real time. NetQ utilizes telemetry and delivers actionable insights about the health of your data center network, integrating the fabric into your DevOps ecosystem.

This demo shows how you can easily validate your fabric configuration, troubleshoot issues using NetQ validations and quickly fix issues to minimize network downtime.

The environment is set with the best-practice configuration for deploying distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model for a [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration to present EVPN fabric with MLAG L2 redundancy on the ToR switches.

With NetQ, you can monitor the physical layer, device inventory, underlay and overlay networks, validate services and protocols, and much more. In addition, you can leverage NetQ to [verify network connectivity](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Verify-Network-Connectivity/) using the powerful NetQ Trace feature. 

NetQ is available in both [CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-Command-Line-Overview/#) and [GUI](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-User-Interface-Overview/). So you can access the UI from the Air sidebar or use the NetQ CLI commands directly from the switches/servers. 

Check out these NetQ Validations demo videos:
- [Network Validation Using the GUI](https://nvdam.widen.net/s/pgt6pwjwmh/ethernet-switches-video-how-to-netq-validation-using-gui-2499417)
- [Network Validation Using the CLI](https://nvdam.widen.net/s/km87wfkd7s/ethernet-switches-video-how-to-netq-network-validation-2499390)

<!-- AIR:page -->

## Demo Environment Access

The fabric is preconfigured to VXLAN Active-Active mode with Symmetric EVPN IRB. NetQ and NetQ agents are preconfigured with all the needed parameters to use this demo. You only need to access NetQ in AIR by pressing the `Launch NetQ` button in the AIR side menu.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/launch_netq.png)

Then, in the pop-up window, you will get your NetQ username and temporary password. Press `LAUNCH` and enter your credentials to login into NetQ (*Once you first login, you must change the default password.*).

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/launch_netq_user_pass.png)

**Note:** Depending on AIR platform usage, in some cases, you will see that NetQ agents are in a "rotten" state or have no information on the outputs below. If so, wait a few minutes to let NetQ get operational and collect all information and try again. 

Use the default access credentials to login the `oob-mgmt-server` (*Once you first login, you must change the default password.*):
 - Username: ***ubuntu***
 - Password: ***nvidia***

Once you login to the `oob-mgmt-server`, you can access any device from it.

You can work from the web-integrated console, use pop-up consoles, or create an SSH service on the `oob-mgmt-server` and access them from it.  
For more information and step-by-step instructions, check out NVIDIA Air [Quick Start](https://docs.nvidia.com/networking-ethernet-software/guides/nvidia-air/Quick-Start/) guide.

To access fabric devices from the `oob-mgmt-server`:

Switches: 
The switches were preset to passwordless authentication from the `oob-mgmt-server`. so just use `cumulus` username - `ssh cumulus@<hostname>` to easily access them. 
```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
```
Servers:
Login to the servers using just the hostname - `ssh <hostname>` (all have the same username - `ubuntu`, which is identical to the `oob-mgmt-server` username).

Default server credentials are:  
 - Username: ***ubuntu***
 - Password: ***nvidia*** 

```bash
ubuntu@oob-mgmt-server:~$ ssh server01
```
<!-- AIR:page -->

## Demo Topology Information 

The topology consists of 8 switches and 4 servers. Each leaf pair is set to MLAG with 2 VLANs (+VRRs), VXLAN and BGP-EVPN configuration. 
Servers are configured to access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.

Open the [Topology View](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/Topology-View/) from the main workbench header and check out the fabric topology and connectivity information. You can hover over the various elements to view data about them.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/topo.png)

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/topo_view1.png)

You can also monitor network IP addressing and Routing information. Check out the [Network Monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/) documentation for more information.

#### Detailed VLANs. IP addressing and VRF information for each switch/server. 

__Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__ | __Virtual IP__ |
| --------- | ------------- | ------- | -------- | ---------------| -------------- |
| server01  | uplink        | RED     | 10       | 10.1.10.101/24 |                |
| server02  | uplink        | RED     | 20       | 10.1.20.102/24 |                |
| server04  | uplink        | RED     | 10       | 10.1.10.104/24 |                |
| server05  | uplink        | RED     | 20       | 10.1.20.105/24 |                |
| leaf01    | vlan10        | RED     | 10       | 10.1.10.2/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.2/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.1/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |                |
| leaf02    | vlan10        | RED     | 10       | 10.1.10.3/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.3/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.2/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |                |
| leaf03    | vlan10        | RED     | 10       | 10.1.10.4/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.4/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.3/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |                |
| leaf04    | vlan10        | RED     | 10       | 10.1.10.5/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.5/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.4/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |                |
| spine01   | lo            |         |          | 10.10.10.101/32|                |
| spine02   | lo            |         |          | 10.10.10.102/32|                |
| spine03   | lo            |         |          | 10.10.10.103/32|                |
| spine04   | lo            |         |          | 10.10.10.104/32|                |

<!-- AIR:page -->

## Fabric Validation

On the main NetQ workbench, you can notice the default `Validation summary` card. This card lets you view the overall health of your network at a glance, giving you a high-level understanding of how well your network is operating. 
![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/validation_summary.png)

You can view more details, select/unselect default validations by expanding the card to a larger view Or expand to full-screen to view all default validations summary and history.  
![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/validation_summary_expand.png)

Check for more details on [Validate Overall Network Health](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Overall-Network-Health/) documentation page.

**Note:** You may notice some `NTP`, `Interfaces` and `MTU` failed validations. Ignore them as they are Air platform-related and won't affect the demo.

NetQ has preconfigured scheduled validations of the most crucial protocols and services by default. They automatically run every 60 minutes to make sure you don't miss issues in your fabric. Check out the [Validate Network Protocol and Service Operations](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Network-Protocol-and-Service-Operations/) for more details and the [Validation Tests Reference](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validation-Checks/) to see all available validation checks.

Before we insert faults into our fabric, let's validate that our crucial protocols and services are set and working correctly. For that, we will create a few on-demand validations.
On the workbench header, press the {{<img src="/images/validation-icon.svg" height="18" width="18">}} `Validation` button and select `Create a validation`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/validations.png)

Set the new validation to run on all switches in the fabric.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/new_validation.png)

As our demo fabric is set to EVPN Symmetric IRB model with Active-Active ToRs (MLAG), let's select the most important validations for us - `BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN`. 
Now, press `Next` at the bottom of the screen.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/select_validation.png)

You can choose to run the validations in one of the 3 times:
- `Past` - Run validations at some point in the past. Might be good for a health check reference between now and then. 
- `Later` - Schedule validations to some time in the future (can be repeatable)
- `Now` - Run on-demand validations (can be repeatable as well)

Press `RUN` to run the validations now and put the results on the `NetQ Workbench`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/run_validations.png)

All selected validations cards should appear on the main workbench. Check that all selected protocols and services validations have passed.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/initial_validation.png)

Now, when we have the reference that our MLAG-BGP-EVPN fabric is operating well, let's insert a few faults to see how NetQ validations help us quickly find misconfigurations and operational faults in the network and minimize downtime.

<!-- AIR:page -->

## Faults Generation

To simulate faults in this fabric, use the preset `faults.yml` playbook from the `oob-mgmt-server`.

Once you logged in, go to the `cumulus_ansible_modules` folder and run the `faults.yml` playbook with a specific fault tag.
For example:
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/                           
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```
For your convenience, we added a quick-fix option for easier fault resolution.
For example:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01-fix
```
But we recommend practicing with Cumulus Linux [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) and fixing them manually.

**Note:** If you manually changed fabric configurations and want to revert all back to the initial demo state, use the `nvue.yml` playbook.
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts
```

<!-- AIR:page -->

### Fault No1

Run `fault01`
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```
Login to `server01` and try pinging `server02`
```bash
ubuntu@server01:~$ ping 10.1.20.102
```
`server01` can't communicate with `server02`, let's troubleshoot why.

Go to NetQ GUI and rerun the same validations as before (`BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN`).

We can see that `MLAG` and `VLAN` validations have failed checks.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/vlan_mlag.png)

Let's check the reason for that. Press on the `View details` of the failed validation check to view its failure reason (you can also use `Show all results` to see all MLAG validation checks results in a full-screen view).

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details.png)

In the sliding window, we see that `leaf01` and `leaf02` have MLAG check failures.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details_view.png)

- `leaf01` - `bond1` interface has a conflict with the peer interface as it's down.
- `leaf02` - `bond1` interface has a conflict with the peer bond interface due to a VLAN mismatch between the peers.

From those errors, we understand that the `bond1` on `leaf02` (peer port) is down due to a VLAN mismatch on the bonds between MLAG peers. Hence, MLAG backup, which in our case is `leaf02` shuts down the MLAG port. Check out MLAG [Peer Link Consistency Check](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#peer-link-consistency-check) validations for more info.

Let's check the `VLAN` validation failure reason for more details.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/vlan_fail.png)

Now, we see the exact VLAN misconfiguration - `bond1` on `lead01` is set to access `VLAN 20` (PVID) and on `leaf02` it's set to `VLAN 10`.

You can also use NetQ CLI to run these validations (from any device in the network)
```bash
cumulus@leaf01:mgmt:~$ netq check mlag
mlag check result summary:

Total nodes         : 4
Checked nodes       : 4
Failed nodes        : 2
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
Conflicted Bonds Test    : 0 warnings, 2 errors
ProtoDown Bonds Test     : passed
SVI Test                 : passed

Conflicted Bonds Test details:
Hostname          Reason
----------------- ---------------------------------------------
leaf01            Bond bond1 in Conflicted state due to peerlin
                  k down
leaf02            Bond bond1 in Conflicted state due to vlan mi
                  smatch on clag interface between clag peers

cumulus@leaf01:mgmt:~$ netq check vlan
vlan check result summary:

Total nodes         : 13
Checked nodes       : 13
Failed nodes        : 1
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Failed Link Count   : 2
Total Link Count    : 168

Link Neighbor VLAN Consistency Test   : passed
Clag Bond VLAN Consistency Test       : 0 warnings, 2 errors

Clag Bond VLAN Consistency Test details:
Hostname          Interface                 VLANs                     Peer              Peer Interface            Peer VLANs                Reason
----------------- ------------------------- ------------------------- ----------------- ------------------------- ------------------------- ---------------------------------------------
leaf01            bond1                     20                        leaf02            bond1                     10                        bond1 PVID (20) mismatch with peer leaf02:bon
                                                                                                                                            d1 (10)
leaf01            bond1                     20                        leaf02            bond1                     10                        bond1 VLAN set (20) mismatch with peer leaf02
                                                                                                                                            :bond1 (10)
```

Let's quickly fix the misconfiguration by checking `bond1` VLAN configuration on both `leaf01` and `leaf02` MLAG peers. 
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands | grep bond1
...
nv set interface bond1-2 bridge domain br_default access 20
...
```
```bash
cumulus@leaf02:mgmt:~$ nv config show -o commands | grep bond1
...
nv set interface bond1 bridge domain br_default access 10
...
```
Fix the access VLAN settings of `bond1` on `leaf01`.
```bash
cumulus@leaf01:mgmt:~$ nv set interface bond1 bridge domain br_default access 10
cumulus@leaf01:mgmt:~$ nv config apply
cumulus@leaf01:mgmt:~$ nv config show -o commands | grep bond1
...
nv set interface bond1 bridge domain br_default access 10
...
```
You can run the quick-fix by executing the `fault01-fix` in the `faults.yml` playbook.
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01-fix
```

Go back to NetQ GUI, and rerun the `MLAG` and `VLAN` validations to verify that all checks passed. Alternatively, you can use the NetQ CLI for that.

**Note:** It could take some time for NetQ to sync the new changes, so if the validation still failed after the fix, rerun it after a couple of minutes.

Ping `server02` from `server01` to verify reachability.
```bash
ubuntu@server01:~$ ping 10.1.20.102
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=1.73 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=0.665 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=0.573 ms
64 bytes from 10.1.20.102: icmp_seq=4 ttl=63 time=0.609 ms

--- 10.1.20.102 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3043ms
rtt min/avg/max/mdev = 0.573/0.894/1.732/0.485 ms
```
<!-- AIR:page -->

### Fault No2 - VLAN and VNI

Run `fault02`.
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```
Login to `server02` and try pinging `server05`
```bash
ubuntu@server02:~$ ping 10.1.20.105
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
From 10.1.20.102 icmp_seq=1 Destination Host Unreachable
From 10.1.20.102 icmp_seq=2 Destination Host Unreachable
From 10.1.20.102 icmp_seq=3 Destination Host Unreachable
From 10.1.20.102 icmp_seq=4 Destination Host Unreachable

--- 10.1.20.105 ping statistics ---
5 packets transmitted, 0 received, +4 errors, 100% packet loss, time 4076ms
pipe 4
```
`server02` can't communicate with `server05`, let's troubleshoot why.

Go to NetQ GUI and rerun the same validations as before (`BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN`).
*********
All validations passed. So what could be the issue?

We know that `server02` and `server05` are in the same subnet and within the same VLAN (`VLAN 20`), but those validations passed. We also know that they are divided by a layer 3 BGP-EVPN fabric. So let's check 

You can see that MLAG and VLAN validations failed:


Let's check why?

Press on the validation check details to see the fail reason:


We 


To fix the issue, login to `leaf03` and `leaf04` (from the `oob-mgmt-server` or console) and check the misconfiguration:
```bash
cumulus@leaf03:mgmt:~$ nv config show -o commands | grep vni
nv set bridge domain br_default vlan 10 vni 10
nv set bridge domain br_default vlan 20 vni 200
nv set vrf RED evpn vni 4001
```
```bash
cumulus@leaf04:mgmt:~$ nv config show -o commands | grep vni
nv set bridge domain br_default vlan 10 vni 10
nv set bridge domain br_default vlan 20 vni 200
nv set vrf RED evpn vni 4001
```

Check `leaf01`/`leaf02` VLAN 20 to VNI mapping:
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands | grep "vlan 20 vni"
nv set bridge domain br_default vlan 20 vni 200
```
```bash
cumulus@leaf02:mgmt:~$ nv config show -o commands | grep "vlan 20 vni"
nv set bridge domain br_default vlan 20 vni 200
```

Fix the VLAN-to-VNI mapping on `leaf03` and `leaf04`:
```bash
cumulus@leaf03:mgmt:~$ nv unset bridge domain br_default vlan 20 vni 200
cumulus@leaf03:mgmt:~$ nv set bridge domain br_default vlan 20 vni 20
cumulus@leaf03:mgmt:~$ nv config apply
cumulus@leaf03:mgmt:~$ nv config show -o commands | grep "vlan 20 vni"
nv set bridge domain br_default vlan 20 vni 20
```
```bash
cumulus@leaf04:mgmt:~$ nv unset bridge domain br_default vlan 20 vni 200
cumulus@leaf04:mgmt:~$ nv set bridge domain br_default vlan 20 vni 20
cumulus@leaf04:mgmt:~$ nv config apply
cumulus@leaf04:mgmt:~$ nv config show -o commands | grep "vlan 20 vni"
nv set bridge domain br_default vlan 20 vni 20
```
You can run the quick-fix by executing the `fault02-fix` in the `faults.yml` playbook:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault02-fix
```
Go back to NetQ GUI, rerun the `MLAG` and `VLAN` validations and verify that all checks passed.

Alternatively, you can use the NetQ CLI to run the validations:
```bash

```
Send ping from `server02` to `server05` to verify reachability:
```bash
ubuntu@server02:~$ ping 10.1.20.105
PING 10.1.20.105 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=1.73 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=0.665 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=0.573 ms
64 bytes from 10.1.20.102: icmp_seq=4 ttl=63 time=0.609 ms

--- 10.1.20.102 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3043ms
rtt min/avg/max/mdev = 0.573/0.894/1.732/0.485 ms
```




<!-- AIR:page -->

### Fault No3 - VRF and VNI
<!-- AIR:page -->

### Fault No4 - BGP EVPN

Run `fault04`
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault04
```
Check the EVPN routes on `leaf01`
```bash
ubuntu@server01:~$ ping 10.1.20.102
```
`server01` can't communicate with `server02`. Let's troubleshoot it.

Go to NetQ GUI and run the `BGP` and `EVPN` validations.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn.png)

Check the failed BGP validation and press `View details` to view the failure reason. We see that `spine01` shows that EVPN address-family is not activated locally and all leaf switches show no EVPN peering with `spine01`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn_1.png)

We understand that EVPN AF is not enabled on `spine01`. But, let's check the EVPN validation failure reason just to make sure no other EVPN-related issues are seen. Press on `View details` on the failed EVPN validation check.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn_2.png)

You can also use NetQ CLI to run these validations (from any device in the network):

```bash
Run BGP validation using NetQ CLI:
```bash
cumulus@leaf01:mgmt:~$ netq check bgp
bgp check result summary:

Total nodes         : 8
Checked nodes       : 8
Failed nodes        : 5
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Failed Sessions     : 8
Total Sessions      : 36


Session Establishment Test   : passed
Address Families Test        : 0 warnings, 8 errors
Router ID Test               : passed
Hold Time Test               : passed
Keep Alive Interval Test     : passed
Ipv4 Stale Path Time Test    : passed
Ipv6 Stale Path Time Test    : passed
Interface MTU Test           : passed


Address Families Test details:
Hostname          VRF             Peer Name         Peer Hostname     Reason                                        Last Changed
----------------- --------------- ----------------- ----------------- --------------------------------------------- -------------------------
leaf01            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:05 2023
                                                                      evpn not activated on peer
leaf02            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:33 2023
                                                                      evpn not activated on peer
leaf03            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:29 2023
                                                                      evpn not activated on peer
leaf04            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:05 2023
                                                                      evpn not activated on peer
spine01           default         swp1              leaf01            BGP session with peer leaf01 swp1: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
spine01           default         swp2              leaf02            BGP session with peer leaf02 swp2: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
spine01           default         swp3              leaf03            BGP session with peer leaf03 swp3: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
spine01           default         swp4              leaf04            BGP session with peer leaf04 swp4: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
cumulus@leaf01:mgmt:~$ netq check evpn
evpn check result summary:

Total nodes         : 4
Checked nodes       : 4
Failed nodes        : 4
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Total VNIs          : 3
Failed EVPN Sessions: 4
Total EVPN Sessions : 12


EVPN BGP Session Test            : 0 warnings, 4 errors
EVPN VNI Type Consistency Test   : passed
EVPN Type 2 Test                 : skipped
EVPN Type 3 Test                 : passed
EVPN Session Test                : passed
Vlan Consistency Test            : passed
Vrf Consistency Test             : passed


EVPN BGP Session Test details:
Hostname          Peer Name         Peer Hostname     Reason                                        Last Changed
----------------- ----------------- ----------------- --------------------------------------------- -------------------------
leaf01            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:14:21 2023
                                                      evpn not activated on peer
leaf02            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:13:46 2023
                                                      evpn not activated on peer
leaf03            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:13:44 2023
                                                      evpn not activated on peer
leaf04            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:14:21 2023
                                                      evpn not activated on peer
```

Check the BGP-EVPN configuration on `spine01`:
```bash
cumulus@spine01:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
```
No EVPN AF was enabled on the peers. Let's check `spine02` for reference:
```bash
cumulus@spine02:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
```
EVPN AF is enabled on the `underlay` peer-group, Let's enable it on `spine01` as well:
```bash
cumulus@spine01:mgmt:~$ nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
cumulus@spine01:mgmt:~$ nv config apply
cumulus@spine01:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
```
**Note:** You can run the quick-fix by executing the `fault01-fix` in the `faults.yml` playbook:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault04-fix
```
Go back to NetQ GUI, and rerun the `BGP` and `EVPN` validations to verify that all checks passed. Alternatively, you can use the NetQ CLI for that.
**Note:** It could take some time for NetQ to sync the new changes, so if the validation still failed after the fix, rerun it after a couple of minutes.
```bash
cumulus@leaf01:mgmt:~$ netq check bgp
bgp check result summary:

Total nodes         : 8
Checked nodes       : 8
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Failed Sessions     : 0
Total Sessions      : 36


Session Establishment Test   : passed
Address Families Test        : passed
Router ID Test               : passed
Hold Time Test               : passed
Keep Alive Interval Test     : passed
Ipv4 Stale Path Time Test    : passed
Ipv6 Stale Path Time Test    : passed
Interface MTU Test           : passed

cumulus@spine01:mgmt:~$ netq check evpn
evpn check result summary:

Total nodes         : 4
Checked nodes       : 4
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Total VNIs          : 3
Failed EVPN Sessions: 0
Total EVPN Sessions : 12


EVPN BGP Session Test            : passed
EVPN VNI Type Consistency Test   : passed
EVPN Type 2 Test                 : skipped
EVPN Type 3 Test                 : passed
EVPN Session Test                : passed
Vlan Consistency Test            : passed
Vrf Consistency Test             : passed
```
### Fault No5 - RoCE Mode

### Fault No6 - Duplicate IP 

Run the fourth fault - `fault06`:

```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault06
```
Login to `server01` and send ping to `server05`:
```bash
ubuntu@server01:~$ ping 10.1.20.102
```
`server01` can't communicate with `server02`. Let's troubleshoot it.

Go to NetQ GUI and run the `BGP` and `EVPN` validations.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn.png)

Check the failed BGP validation and press `View details` to view the failure reason. We see that `spine01` shows that EVPN address-family is not activated locally and all leaf switches show no EVPN peering with `spine01`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn_1.png)

We understand that EVPN AF is not enabled on `spine01`. But, let's check the EVPN validation failure reason just to make sure no other EVPN-related issues are seen. Press on `View details` on the failed EVPN validation check.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn_2.png)

You can also use NetQ CLI to run these validations (from any device in the network):

```bash
Run BGP validation using NetQ CLI:
```bash
cumulus@leaf01:mgmt:~$ netq check bgp
bgp check result summary:

Total nodes         : 8
Checked nodes       : 8
Failed nodes        : 5
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Failed Sessions     : 8
Total Sessions      : 36


Session Establishment Test   : passed
Address Families Test        : 0 warnings, 8 errors
Router ID Test               : passed
Hold Time Test               : passed
Keep Alive Interval Test     : passed
Ipv4 Stale Path Time Test    : passed
Ipv6 Stale Path Time Test    : passed
Interface MTU Test           : passed


Address Families Test details:
Hostname          VRF             Peer Name         Peer Hostname     Reason                                        Last Changed
----------------- --------------- ----------------- ----------------- --------------------------------------------- -------------------------
leaf01            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:05 2023
                                                                      evpn not activated on peer
leaf02            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:33 2023
                                                                      evpn not activated on peer
leaf03            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:29 2023
                                                                      evpn not activated on peer
leaf04            default         swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:33:05 2023
                                                                      evpn not activated on peer
spine01           default         swp1              leaf01            BGP session with peer leaf01 swp1: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
spine01           default         swp2              leaf02            BGP session with peer leaf02 swp2: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
spine01           default         swp3              leaf03            BGP session with peer leaf03 swp3: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
spine01           default         swp4              leaf04            BGP session with peer leaf04 swp4: AFI/SAFI e Thu Aug  3 08:32:45 2023
                                                                      vpn not activated locally
cumulus@leaf01:mgmt:~$ netq check evpn
evpn check result summary:

Total nodes         : 4
Checked nodes       : 4
Failed nodes        : 4
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Total VNIs          : 3
Failed EVPN Sessions: 4
Total EVPN Sessions : 12


EVPN BGP Session Test            : 0 warnings, 4 errors
EVPN VNI Type Consistency Test   : passed
EVPN Type 2 Test                 : skipped
EVPN Type 3 Test                 : passed
EVPN Session Test                : passed
Vlan Consistency Test            : passed
Vrf Consistency Test             : passed


EVPN BGP Session Test details:
Hostname          Peer Name         Peer Hostname     Reason                                        Last Changed
----------------- ----------------- ----------------- --------------------------------------------- -------------------------
leaf01            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:14:21 2023
                                                      evpn not activated on peer
leaf02            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:13:46 2023
                                                      evpn not activated on peer
leaf03            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:13:44 2023
                                                      evpn not activated on peer
leaf04            swp51             spine01           BGP session with peer spine01 swp51: AFI/SAFI Thu Aug  3 08:14:21 2023
                                                      evpn not activated on peer
```

Check the BGP-EVPN configuration on `spine01`:
```bash
cumulus@spine01:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
```
No EVPN AF was enabled on the peers. Let's check `spine02` for reference:
```bash
cumulus@spine02:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
```
EVPN AF is enabled on the `underlay` peer-group, Let's enable it on `spine01` as well:
```bash
cumulus@spine01:mgmt:~$ nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
cumulus@spine01:mgmt:~$ nv config apply
cumulus@spine01:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
```
**Note:** You can run the quick-fix by executing the `fault01-fix` in the `faults.yml` playbook:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault04-fix
```
Go back to NetQ GUI, and rerun the `BGP` and `EVPN` validations to verify that all checks passed. Alternatively, you can use the NetQ CLI for that.
**Note:** It could take some time for NetQ to sync the new changes, so if the validation still failed after the fix, rerun it after a couple of minutes.
```bash
cumulus@leaf01:mgmt:~$ netq check bgp
bgp check result summary:

Total nodes         : 8
Checked nodes       : 8
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Failed Sessions     : 0
Total Sessions      : 36


Session Establishment Test   : passed
Address Families Test        : passed
Router ID Test               : passed
Hold Time Test               : passed
Keep Alive Interval Test     : passed
Ipv4 Stale Path Time Test    : passed
Ipv6 Stale Path Time Test    : passed
Interface MTU Test           : passed

cumulus@spine01:mgmt:~$ netq check evpn
evpn check result summary:

Total nodes         : 4
Checked nodes       : 4
Failed nodes        : 0
Rotten nodes        : 0
Warning nodes       : 0
Skipped nodes       : 0

Additional summary:
Total VNIs          : 3
Failed EVPN Sessions: 0
Total EVPN Sessions : 12


EVPN BGP Session Test            : passed
EVPN VNI Type Consistency Test   : passed
EVPN Type 2 Test                 : skipped
EVPN Type 3 Test                 : passed
EVPN Session Test                : passed
Vlan Consistency Test            : passed
Vrf Consistency Test             : passed
```

<!-- AIR:page -->

You can use NetQ GUI or CLI to monitor real-time and past events of the entire network. The default `Events` card on the main NetQ workbench provides a quick indication of the fabric operational changes, reconfigurations, failures, etc.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/events_card.png)

As with all NetQ cards, you can expand its view to get more information. Or go to its full-screen view - the `Events Dashboard`. In this dashboard, you can view events across the entire fabric, or a specific device(s), then filter them according to their type, severity, or time frame. There is a 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/events_dashboard.png)

Learn more on the [Monitor Events](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Events-and-Notifications/Monitor-System-Events/) documentation page.