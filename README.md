<!-- AIR:tour -->

# Network Troubleshooting with NVIDIA NetQ

NVIDIA [NetQ](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/)™ is a highly scalable, modern network operations toolset that provides [monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/), troubleshooting, and [validation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/) of your Cumulus and SONiC fabrics in real time. NetQ utilizes telemetry and delivers actionable insights about the health of your data center network, integrating the fabric into your DevOps ecosystem.

This demo shows how you can easily validate and troubleshoot fabric configuration using NetQ and quickly fix issues to minimize network downtime.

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

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/topo_view.png)

You can also monitor network IP addressing and Routing information. Check out the [Network Monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/) documentation for more information.

#### Detailed VLANs. IP addressing and VRF information for each switch/server. 

__Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__ |
| --------- | ------------- | ------- | -------- | ---------------|
| server01  | uplink        | RED     | 10       | 10.1.10.101/24 |
| server02  | uplink        | RED     | 20       | 10.1.20.102/24 |
| server04  | uplink        | RED     | 10       | 10.1.10.104/24 |
| server05  | uplink        | RED     | 20       | 10.1.20.105/24 |
| leaf01    | vlan10        | RED     | 10       | 10.1.10.2/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.2/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.1/32  |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |
| leaf02    | vlan10        | RED     | 10       | 10.1.10.3/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.3/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.2/32  |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |
| leaf03    | vlan10        | RED     | 10       | 10.1.10.4/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.4/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.3/32  |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |
| leaf04    | vlan10        | RED     | 10       | 10.1.10.5/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.5/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | lo            | default |          | 10.10.10.4/32  |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |
| spine01   | lo            |         |          | 10.10.10.101/32|
| spine02   | lo            |         |          | 10.10.10.102/32|
| spine03   | lo            |         |          | 10.10.10.103/32|
| spine04   | lo            |         |          | 10.10.10.104/32|

<!-- AIR:page -->

## Fabric Validation

Before we insert faults into our fabric, let's validate that everything is set and working correctly. For that, we will use the NetQ Validations feature.

Go to NetQ, press the `Validation` button on the workbench header and select `Create a validation`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/validations.png)

Set the new validation to run on all switches in the fabric:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/new_validation.png)

As the fabric is set to EVPN Symmetric IRB model with Active-Active ToRs, let's select the most important validations to run - `BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN` and press `Next` at the bottom of the screen:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/select_validation.png)

Run the validations `Now` and put the results on the `NetQ Workbench`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/run_validations.png)

All selected validations cards should appear on the main workbench. Check that all validations have passed.

e.g.
![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/initial_validation.png)


<!-- AIR:page -->

## Faults Generation

To simulate faults in this fabric, you should run the preset playbook from the `oob-mgmt-server`.

Once you logged in, you should go to the `cumulus_ansible_modules` folder and run the `faults.yml` playbook with a specific fault tag.

e.g.
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/                           
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```
For your convenience, we added a quick-fix option for easier fault resolution. But we recommend fixing them yourself and having hands-on practice with [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-55/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/).

e.g.
```bash
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01-fix
```

### Fault No1

Run the first fault - `fault01`:

```bash
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```

Go back to NetQ and run the same set of validations as before (`BGP`, `EVPN`, `MLAG`, `VLAN` and `VXLAN`).

You can see that MLAG `Failed`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail.png)

Let's check why. Press on the failed validation check `View details` to view specific failed check results (you can use `Show all results` to see all MLAG validation checks).

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details.png)

In the sliding window, we see that `leaf01` and `leaf02` have MLAG failures:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details_view.png)

- `leaf01` - `bond1` interface has a conflict with the peer interface as it's down.
- `leaf02` - `bond1` interface has a conflict with the peer bond interface due to a VLAN mismatch between the peers.

We already understand that there is a VLAN configuration issue of `bond1` between peers. But let's check the second MLAG validation check to get more info.
![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details_2.png.png)

We see that there is a VLAN membership and PVID mismatch between `bond1` on both MLAG peers. Hence, `bond1` on `leaf02` (MLAG Backup) is down. Check out MLAG [Peer Link Consistency Check](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#peer-link-consistency-check) validations for more info.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/mlag_fail_details_view_2.png)

Let's check the VLAN configuration on both MLAG peers. Login to `leaf01` (from the `oob-mgmt-server` or console) and check `bond1` configuration:
```bash
cumulus@leaf01:mgmt:~$ nv config show -o commands | grep bond1
...
nv set interface bond1-2 bridge domain br_default access 20
...
```
Now, check `bond1` VLAN configuration on `leaf02`:
```bash
cumulus@leaf02:mgmt:~$ nv config show -o commands | grep bond1
...
nv set interface bond1 bridge domain br_default access 10
...
```
Fix the access VLAN setting on bond1:
```bash
cumulus@leaf01:mgmt:~$ nv set interface bond1 bridge domain br_default access 10
cumulus@leaf01:mgmt:~$ nv config apply
cumulus@leaf01:mgmt:~$ nv config show -o commands | grep bond1
...
nv set interface bond1 bridge domain br_default access 10
...
```
You can run the quick-fix by executing the `fault01-fix` in the `faults.yml` playbook:
```bash
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01-fix
```
Go back to NetQ GUI, rerun the `MLAG` and `VLAN` validations and verify that all checks passed.

Alternatively, you can use the NetQ CLI to run the validations:
```bash
cumulus@leaf01:mgmt:~$ netq check mlag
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

### Fault No2

Run the first fault - `fault02`:

```bash
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault01
```

Go back to NetQ and run the same set of validations.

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
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/faults.yml -i inventories/evpn_symmetric/hosts --tags fault02-fix
```
Go back to NetQ GUI, rerun the `MLAG` and `VLAN` validations and verify that all checks passed.

Alternatively, you can use the NetQ CLI to run the validations:
```bash
cumulus@leaf01:mgmt:~$ netq check mlag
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

## Flow Analysis Job Creation

 NetQ acquires all information from the NetQ Agent installed on the switch. But FA sets sampling rules on the switch and uses the default access profile to access it. The default credentials in the access profile are set to `cumulus/cumulus`. 
As this environment uses non-default credentials, you have to change them prior to running the FA job.

To change the default access profile, go to the NetQ main menu and select `Manage Switches` 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/manage_switches.png)

Then, press on `View profile` on the `Access profiles` card:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/view_profile.png)

Now, select the `Netq-Default` profile and press on the `Pencil` to edit it.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/edit_profile.png)

In the opened pop-up window, set the following credentials in the `Basic` authentication type and press `Update` to apply:

 - Username: ***cumulus***
 - Password: ***CumulusLinux!*** 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/apply_creds.png)

Check out the [Credentials and Profiles](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Configuration/Lifecycle-Management/Credential-Management/) documentation for more information.

Create a new FA job, Press the `Flow Analysis` button on the workbench and select `Create new flow analysis`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/fa.png)

On the next page, you can find application and monitoring parameters to create an FA job that matches the simulated traffic in this demo (you don't have to use all of them).

**Note:** NetQ supports only **one** FA job at a time. So before creating another job, let the running one complete or stop it manually. When a job is stopped, you get limited path information and details.

Here is an example of job configuration:

**Note:** For the sake of demonstrating FA in a virtual simulation environment, use VRF `default` for all jobs.  

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/app_params.png)

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/monitor_set.png)

Once the FA job is set, press `FINISH`. The FA job will start and its card will appear on the workbench 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/fa_card.png)

While data is being analyzed, the card will update in real-time

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/fa_card_1.png)

Hover over the job card and click on `view details` button to go the FA dashboard 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/fa_card_2.png)

In the dashboard you will find all the details on the analyzed traffic flow

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/network_tshoot_netq/images/fa_dash.png)

Check out the [Flow Analysis](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Flow-Analysis/) documentation to detailed information about all FA job dashboard elements.

<!-- AIR:page -->

## FA Jobs Parameters

Use the following FA jobs parameters to analyze the predefined traffic flow.

**Note:** For the sake of demonstrating FA in a virtual simulation environment, use VRF `default` for all jobs.  

`server01` to `server05` TCP traffic:

***Application Parameters:***
 - Source IP: *10.1.10.101*
 - Destination IP: *10.1.20.105* 
 - Source Port: *None*
 - Destination Port: 11155
 - Protocol: *TCP*
 - VRF: *default*

***Monitor Settings:***
 - Name: *srv1_srv5_TCP*
 - Lifetime in minutes: *10*
 - When: *Run now*
 - Bi-directional sampling: *Yes*
 - Sampling rate: *Low*

`server02` to `server04` UDP traffic:

***Application Parameters:***
 - Source IP: *10.1.20.102*
 - Destination IP: *10.1.10.104* 
 - Source Port: *None*
 - Destination Port: 22244
 - Protocol: *UDP*
 - VRF: *default*

***Monitor Settings:***
 - Name: *srv2_srv4_UDP*
 - Lifetime in minutes: *10*
 - When: *Run now*
 - Bi-directional sampling: *No*
 - Sampling rate: *Low*

`server03` to `server06` traffic:

***Application Parameters:***
 - Source IP: *10.1.30.103*
 - Destination IP: *10.1.30.106* 
 - Source Port: *None*
 - Destination Port: 33366
 - Protocol: *TCP*
 - VRF: *default*

***Monitor Settings:***
 - Name: *srv3_srv6_TCP*
 - Lifetime in minutes: *10*
 - When: *Run now*
 - Bi-directional sampling: *Yes*
 - Sampling rate: *Low*

<!-- AIR:page -->

## Automation

If you want to make configuration changes or reapply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook stored on the `oob-mgmt-server`. 

This playbook creates the NVUE `startup.yaml` file, which is the startup-configuration file of the switch. The servers get configured by this playbook as well.

1. Login to the `oob-mgmt-server`
2. Enter to the `cumulus_ansible_modules` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/
```
3. Make sure you are on the `network_tshoot_netq` branch:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git status | grep network_tshoot_netq
On branch network_tshoot_netq
Your branch is up to date with 'origin/network_tshoot_netq'.
```
*In case you or on other branch, use the `git checkout` command to move the `network_tshoot_netq` branch*
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git checkout evpn_demo_nvue
```
4. Vreify `oob-mgmt-server` still can connect to all topology devices using ansible `ping` module:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible pod1 -i inventories/evpn_symmetric/hosts -m ping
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
```
5. Run `nvue.yaml` ansible playbook to deploy the demo on the fabric:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts
```
<!-- AIR:tour -->
?cache=13