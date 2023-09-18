<!-- AIR:tour -->

# Network Troubleshooting with NVIDIA NetQ

NVIDIA [NetQ](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/)™ is a highly scalable, modern network operations toolset that provides [monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/), troubleshooting, and [validation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/) of your Cumulus and SONiC fabrics in real time. NetQ utilizes telemetry and delivers actionable insights about the health of your data center network, integrating the fabric into your DevOps ecosystem.

This demo shows a glimpse of NetQ's powerful [validation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/) feature which you can leverage to easily validate your fabric configuration, troubleshoot issues, and quickly fix issues to minimize network downtime.

The environment is set with the best-practice configuration for deploying distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model for a [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration to present EVPN fabric with MLAG L2 redundancy on the ToR switches. In this demo, using the validation checks, you will troubleshoot a few issues with these protocols.

With NetQ, besides the validation checks, you can also monitor the physical layer, device inventory, underlay and overlay networks, and much more. In addition, you can leverage NetQ to [verify network connectivity](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Verify-Network-Connectivity/) using the advanced NetQ Trace feature. 

NetQ is available in both [CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-Command-Line-Overview/#) and [GUI](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-User-Interface-Overview/). So you can access the UI from the Air sidebar or use the NetQ CLI commands directly from the switches/servers. 

Before you proceed with the demo, we encourage you to check out these NetQ Validations demo videos:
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
| leaf01    | bond1 (swp1)  |         | 10       |                |                |
|           | bond2 (swp2)  |         | 20       |                |                |
|           | vlan10        | RED     | 10       | 10.1.10.2/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.2/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.1/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |                |
| leaf02    | bond1 (swp1)  |         | 10       |                |                |
|           | bond2 (swp2)  |         | 20       |                |                |
|           | vlan10        | RED     | 10       | 10.1.10.3/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.3/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.2/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |                |
| leaf03    | bond1 (swp1)  |         | 10       |                |                |
|           | bond2 (swp2)  |         | 20       |                |                |
|           | vlan10        | RED     | 10       | 10.1.10.4/24   | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.4/24   | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.3/32  |                |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |                |
| leaf04    | bond1 (swp1)  |         | 10       |                |                |
|           | bond2 (swp2)  |         | 20       |                |                |
|           | vlan10        | RED     | 10       | 10.1.10.5/24   | 10.1.10.1/24   |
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

You can view more details, and select/unselect default validations by expanding the card to a larger view or expand to full-screen to view all default validations summary and history.  

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/validation_summary_expand.png)

Check out the [Validate Overall Network Health](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Overall-Network-Health/) documentation page for more details.

**Note:** You may notice some failed validations such as `NTP`, `Interfaces` and `MTU`. Ignore them as they are Air platform-related and won't affect the demo.

NetQ has default, preconfigured scheduled validations of the most crucial protocols and services. They automatically run every 60 minutes to make sure you don't miss issues in your fabric. Check out the [Validate Network Protocol and Service Operations](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Network-Protocol-and-Service-Operations/) for more details and the [Validation Tests Reference](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validation-Checks/) to see all available validation checks.

Before we simulate faults in the fabric, let's validate that all crucial protocols and services are configured and working correctly. For that, let's create a few on-demand validations.

On the workbench header, press the <img src="/images/validation-icon.svg" height="18" width="18"> `Validation` button and select `Create a validation`

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/validations.png)

**Note:** You can check the `Existing validations` and default `Scheduled validations` from this dropdown menu.

Validations can run on all switches in the fabric or group(s) of switches (e.g. leaf or spine switches only, etc.). Check out [Validate Device Groups](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Network-Protocol-and-Service-Operations/#validate-device-groups) documentation for more details.

We will create new validations and set them to run on all switches in the fabric.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/new_validation.png)

As this demo is set to EVPN Symmetric IRB model with Active-Active ToRs (MLAG), let's select validations for `BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN` protocols. 
Press `Next` to move to the next screen.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/select_validation.png)

You can choose to run on-demand validations in one of the 3 times:
- `Past` - Run validations at some point in the past. This option is very useful for health check reference between now and then (to revert changes that cause issues). 
- `Later` - Schedule validations for some time in the future (can be repeatable).
- `Now` - Run on-demand validations (can be repeatable as well).

Press `RUN` to run the validations now and put the results on the `NetQ Workbench` 

**Note:** You can select different workbench to place validation cards if available. Check out [Focus Your Monitoring Using Workbenches](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-User-Interface-Overview/Focus-Your-Montoring-Using-Workbenches) for more details.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/run_validations.png)

All selected validation cards should appear on the main workbench. Check that all selected protocols and services validation checks have passed.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/initial_validation.png)

Now, after we have got a reference that our MLAG-BGP-EVPN fabric is operating well, let's insert some faults and see a few examples of how NetQ validation checks help us quickly identify misconfigurations and operational faults in the network.

<!-- AIR:page -->

## Faults Generation

To simulate faults in this fabric, use the preset `faults.yml` playbook located on the `oob-mgmt-server`.

Once you logged in to the mgmt. server, go to the `cumulus_ansible_modules` folder and run the `faults.yml` playbook with a specific fault tag.
For example:
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/                           
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```
For your convenience, we added a quick-fix option for easier fault resolution. But we recommend practicing with Cumulus Linux [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) and fixing them manually.

For example:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01-fix
```

**Note:** If you manually changed fabric configurations and want to revert all back to the initial demo state, use the `nvue.yml` playbook.
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts
```

<!-- AIR:page -->

### Fault No1

Run `fault01` tag
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```
Login to `server01` and try sending ping to `server02`
```bash
ubuntu@server01:~$ ping 10.1.20.102
```
`server01` can't communicate with `server02`, let's troubleshoot. Go back to NetQ GUI and rerun the validations we initially used - `BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN`.

We can see that some of the `MLAG` and `VLAN` validation checks have failed.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/vlan_mlag.png)

Let's have a closer look at the `MLAG` faults. Press on the `View details` of the `Conflicted bonds` failed validation check to view why it failed. You can also use the `Show all results` option on the bottom-right corner of the card to see all validation checks results in a full-screen view.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details.png)

In the opened sliding window, we see that `leaf01` and `leaf02` have MLAG check errors.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details_view.png)

Let's analyze the failure reasons:

- `leaf01` - `bond1` interface has a conflict with the peer interface as it's down.
- `leaf02` - `bond1` interface has a conflict with the peer bond interface due to a VLAN mismatch between the peers.

From those errors, we learn that `bond1` MLAG port on `leaf02` is down due to a bond VLAN mismatch between MLAG peers. When a VLAN mismatch happens between MLAG peers, the MLAG backup peer shuts down its bond interface (we also understand that `leaf02` is the MLAG slave). 
Check out MLAG [Peer Link Consistency Check](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#peer-link-consistency-check) validations for more details and scenarios.

Now, we understand that the problem in our fabric is related to VLAN configuration. Let's check the failed `VLAN` validation checks. Press on the `View details` of the `Clag Bond VLAN Consistency` failed validation check.

In the opened sliding window, we see the exact VLAN misconfiguration - `bond1` on `leaf01` is set to access `VLAN 20` (PVID) and on `leaf02` it's set to `VLAN 10`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/vlan_fail.png)

Let's examine how we could identify this issue using NetQ CLI. You can run NetQ validations from any device in the network.

Run `MLAG` and `VLAN` validations using the `netq check mlag` and `netq check vlan` commands.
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

We can see the same failure reasons:
`MLAG`:
```bash
Conflicted Bonds Test details:
Hostname          Reason
----------------- ---------------------------------------------
leaf01            Bond bond1 in Conflicted state due to peerlin
                  k down
leaf02            Bond bond1 in Conflicted state due to vlan mi
                  smatch on clag interface between clag peers
```
`VLAN`:
```bash
Clag Bond VLAN Consistency Test details:
Hostname          Interface                 VLANs                     Peer              Peer Interface            Peer VLANs                Reason
----------------- ------------------------- ------------------------- ----------------- ------------------------- ------------------------- ---------------------------------------------
leaf01            bond1                     20                        leaf02            bond1                     10                        bond1 PVID (20) mismatch with peer leaf02:bon
                                                                                                                                            d1 (10)
leaf01            bond1                     20                        leaf02            bond1                     10                        bond1 VLAN set (20) mismatch with peer leaf02
                                                                                                                                            :bond1 (10)
```

Let's fix the VLAN misconfiguration using NVUE CLI. First, let's check the VLAN configuration of `bond1` on both `leaf01` and `leaf02` MLAG peers. 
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

From the fabric description and VLAN details we saw at the beginning, we know that all servers are set to `access VLAN X` on the leaf switches, and `bond1` should be set to access `VLAN 10` 

__Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__ | __Virtual IP__ |
| --------- | ------------- | ------- | -------- | ---------------| -------------- |
| leaf01    | bond1 (swp1)  |         | 10       |                |                |
|           | bond2 (swp2)  |         | 20       |                |                |

Configure the `bond1` interface on `leaf01` to access `VLAN 10`.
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

Now, go back to NetQ GUI to verify the issue was fixed and the fabric works properly. Run the `MLAG` and `VLAN` validations again and verify that all checks have passed. Alternatively, you can run the validations using the NetQ CLI from any device in the fabric.

**Note:** It could take some time for NetQ to sync the new changes, so if validations still fail after the fix, rerun them after a few of minutes.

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

<!-- ### Fault No2 - VLAN and VNI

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
<!-- ### Fault No3 - VRF and VNI -->
<!-- AIR:page -->
### Fault No2

Run `fault02` tag
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault02
```

In this scenario, you noticed that `server03` and `server04` don't reach their full bandwidth. Then you started to investigate a bit further and saw that one of the bond's physical interfaces (`eth2`) on both servers doesn't send or receive traffic. 

As we saw in fault no.1, this could point out to an MLAG issue. Let's check the MLAG service on `leaf03` and `leaf04` switches.

Go to NetQ GUI and run the `MLAG` validation.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_sysmac.png)

There are a few failed checks and one in a warning state. You can scroll over the validation checks in the card and press on the `view details` for each check, or check all validation results by pressing `Show all results` on the card. Let's go with the all results view.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_sysmac_details.png)

In the opened validation dashboard, we can see that `MLAG SYSMAC`, `Protodown bonds`, and `Spanning tree` checks have failed and `Single home` is in a warning state. We also see that the `Failed nodes` are `leaf03` and `leaf04`.

Let's start by checking the details of the `Protodown bonds` failed validation check. Press on `view details`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_sysmac_protodown_bonds.png)

In the opened sliding window, we see that both `bond01` and `bond02` ports on `leaf04` are down due to **MLAG system MAC** mismatch

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_sysmac_protodown_bonds_details.png)

Now that we understand the issue is related to MLAG system-MAC configuration, let's examine the `MLAG SYSMAC` failed validation check for more details on the problem. Press on `view details`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_sysmac_mlag_sysmac.png)

In the opened sliding window, we see the MLAG system MACs configured on both MLAG peers are inconsistent
- `leaf03` - 44:38:39:be:ef:aa
- `leaf04` - 44:38:39:be:ef:bb

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_sysmac_mlag_sysmac_details.png)

Since MLAG requires the same system MAC to be set on both MLAG peers (and should be different on each pair on the fabric), a mismatch will lead to MLAG backup (`leaf04`) shutting down its MLAG ports and causing MLAG to be single-homed (another validation check that failed). Check out MLAG [Peer Link Consistency Check](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#peer-link-consistency-check) validations for more details and scenarios.

Let's examine how we could identify this issue using NetQ CLI. You can run NetQ validations from any device in the network.

Run the `MLAG` validation using the `netq check mlag` command.
```bash
cumulus@leaf03:mgmt:~$ netq check mlag
mlag check result summary:

Total nodes         : 4
Checked nodes       : 4
Failed nodes        : 2
Rotten nodes        : 0
Warning nodes       : 1
Skipped nodes       : 0

Peering Test             : passed
Backup IP Test           : passed
Clag SysMac Test         : 0 warnings, 2 errors
VXLAN Anycast IP Test    : passed
Bridge Membership Test   : passed
Spanning Tree Test       : 0 warnings, 2 errors
Dual Home Test           : passed
Single Home Test         : 2 warnings, 0 errors
Conflicted Bonds Test    : passed
ProtoDown Bonds Test     : 0 warnings, 2 errors
SVI Test                 : passed

Clag SysMac Test details:
Hostname          Reason
----------------- ---------------------------------------------
leaf03            Sysmac 44:38:39:be:ef:aa inconsistent with cl
                  ag peer leaf04 44:38:39:be:ef:bb
leaf04            Sysmac 44:38:39:be:ef:bb inconsistent with cl
                  ag peer leaf03 44:38:39:be:ef:aa

Spanning Tree Test details:
Hostname          Reason
----------------- ---------------------------------------------
leaf03            Bridge ID mismatch with peer leaf04
leaf04            Bridge ID mismatch with peer leaf03

Single Home Test details:
Hostname          Reason
----------------- ---------------------------------------------
leaf03            Bond bond1 is singly connected
leaf03            Bond bond2 is singly connected

ProtoDown Bonds Test details:
Hostname          Reason
----------------- ---------------------------------------------
leaf04            Bond bond1 in protodown state due to system-m
                  ac-mismatch
leaf04            Bond bond2 in protodown state due to system-m
                  ac-mismatch
```

We know that each MLAG pair in the fabric must have different MLAG system MAC, let's check the MLAG system-MAC configuration on `leaf01` and `leaf01` (it is enough to check only one since no validation errors were seen on those switches):
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands | grep "mlag mac-address"
nv set mlag mac-address 44:38:39:BE:EF:AA
```
Now, we know that the `leaf01-leaf02` MLAG pair has a system MAC of `44:38:39:BE:EF:AA`, we understand that `leaf03` has a misconfiguration.
```bash
cumulus@leaf03:mgmt:~$ nv config show -o commands | grep "mlag mac-address"
nv set mlag mac-address 44:38:39:BE:EF:AA
```
Let's set the correct MLAG system MAC on `leaf03`.
```bash
cumulus@leaf03:mgmt:~$ nv set mlag mac-address 44:38:39:BE:EF:BB
cumulus@leaf03:mgmt:~$ nv config apply
cumulus@leaf03:mgmt:~$ nv config show -o commands | grep "mlag mac-address"
nv set mlag mac-address 44:38:39:BE:EF:BB
```
**Note:** You can run the quick-fix by executing the `fault02-fix` in the `faults.yml` playbook:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault02-fix
```
Now, go back to NetQ GUI to verify the issue was fixed and the fabric works properly. Run the `MLAG` validation again and verify that all checks have passed. Alternatively, you can run the validation using the NetQ CLI from any device in the fabric.

**Note:** It could take some time for NetQ to sync the new changes, so if validations still fail after the fix, rerun them after a few of minutes.

```bash
cumulus@leaf03:mgmt:~$ netq check mlag
mlag check result summary:

Total nodes         : 4
Checked nodes       : 4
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

### Fault No3

Run `fault03` tag
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault03
```
In this scenario, you noticed that your overlay traffic from `leaf01` and `leaf02` to `leaf03` and `leaf04` is not sent over all underlay links. It could be a routing problem so let's check it. 

Go to NetQ GUI and run `BGP` and `EVPN` validations.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn.png)

We see that both `BGP` and `EVPN` validations have failed Checks. Let's start by examining the datails of the `BGP`-`Address families` failed validation check. Press on `View details`.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn_1.png)

In the opened sliding window, we see issues on all leaf switches and `spine01`. If we look closer, we can notice that all issues are related to `spine01`. 
- leaf switches shows that EVPN AF is not activate on peer (`spine01`)
- `spine01` shows that EVPN AF is not activated locally

From this output we can conclude that the EVPN session between `spine01` and all leaf swiches is not established abd this explains our network behavior. But, let's check what the `EVPN BGP session` validation check tells us. Press on `View details` on the failed EVPN validation check.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/bgp_evpn_2.png)

In the opened sliding window, we see only the leaf switches errors which ppoints out on the issue - EVPN address-family is not enabled on peer `spine01`.

Let's examine how we could identify this issue using NetQ CLI. You can run NetQ validations from any device in the network.

Run `BGP` and `EVPN` validations using the `netq check bgp` and `netq check evpn` commands.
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

Before fixing the issue, let's first check the BGP-EVPN configuration on a working spine switch e.g. `spine02`:
```bash
cumulus@spine02:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
nv set vrf default router bgp peer-group underlay address-family l2vpn-evpn enable on
```
Now, let's compare to `spine01`:
```bash
cumulus@spine01:mgmt:~$ nv config show -o commands | grep evpn
nv set evpn enable on
nv set vrf default router bgp address-family l2vpn-evpn enable on
```
We see that no EVPN AF was enabled on any BGP neighbor.

On `spine02`, EVPN AF is enabled on the `underlay` peer-group, Let's enable it on `spine01` as well:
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
Now, go back to NetQ GUI to verify the issue was fixed and the fabric works properly. Run the `BGP` and `EVPN` validations again and verify that all checks have passed. Alternatively, you can run the validation using the NetQ CLI from any device in the fabric.

**Note:** It could take some time for NetQ to sync the new changes, so if validations still fail after the fix, rerun them after a few of minutes.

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
<!-- ### Fault No5 - RoCE Mode -->

<!-- ### Fault No6 - Duplicate IP  -->



<!-- ### Fault No7 - MTU -->



<!-- AIR:page -->

These were a few examples of how you can troublshoot fabrcis using NetQ validations. But running validations is not the only place you can monitor issues in the fabric. NetQ [Events](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Events-and-Notifications/Monitor-System-Events/) are avaliable from the GUI or CLI provides visibility into real-time and past events of the entire network. The default `Events` card on the main NetQ workbench provides a quick indication of the fabric operational changes, reconfigurations, failures, etc.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/events_card.png)

As with all NetQ cards, you can expand its view to get more information or go to its full-screen view - the `Events Dashboard`. In this dashboard, you can view events across the entire fabric, or a specific device(s), filter them according to their type, severity, or time frame, and event suppress unwanted events. 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/events_dashboard.png)

Learn more on the [Monitor Events](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Events-and-Notifications/Monitor-System-Events/) documentation page.

In addition, NetQ has a couple of very powerful hardware realted features - [What Just Happened](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Events-and-Notifications/Monitor-WJH-Events/) and [Flow Analysis](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Flow-Analysis/).
These fatures are only avaliable on a physical switches as they take information form the ASIC.

You can check out the [NetQ Flow Analysis](https://air.nvidia.com/marketplace?demo_id=649868d2-8c6c-4817-a4c3-fc904f4b0f8f) demo in Air maketplace to see a synthetic simulation of this feature.

Also, check out these demo videos for more information:
- [Troubleshooting Application Performance With Flow Analysis using the GUI](https://nvdam.widen.net/s/blrpbp2cqp/ethernet-switches-how-to-netq-netq-flow-analysis-gui-2499363)
- [Diagnose Network Problems Faster with NVIDA WJH](https://nvdam.widen.net/s/rgpxzvzbpw/diagnose-network-problems-faster-with-nvidia-wjh-2656938)
- [gNMI Streaming of NVIDIA WJH Events](https://nvdam.widen.net/s/dgk9lfxp75/gnmi-streaming-of-nivida-wjh-for-3rd-party-integration-2656911)



