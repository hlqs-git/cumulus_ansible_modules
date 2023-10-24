<!-- AIR:tour -->

# NVIDIA NetQ Flow-Analysis

This environment demonstrates the NetQ [Flow Analysis](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Flow-Analysis/) feature.

NetQ Flow Analysis (FA) allows you to analyze active traffic flows of a specific application running in the network. It samples TCP or UDP data on every NVIDIA Spectrum switch running Cumulus Linux (CL) 5.0 and above. It then provides hop-by-hop latency and buffers utilization statistics across all paths that the traffic takes from host A to host B.

In addition, FA monitors What Just Happened ([WJH](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Configuration/Manage-Events-and-Notifications/Monitor-WJH-Events/)) events and records any drops related to the analyzed flow. 

FA works both in greenfield and brownfield deployments. It can analyze traffic paths that have unsupported switches. An unsupported switch could be Spectrum with an older CL version, SONiC or another vendor. If the traffic flow takes a path with two consecutive unsupported switches, FA will analyze the path up to them and stop.

In this demo, we simulate TCP and UDP traffic flows between servers. The traffic is sent over a leaf-spine topology via different paths so that you can examine those paths discovered by FA, including the average latency and buffer utilization.

*NOTE:* As this demo runs on a virtual environment using Cumulus VX, latency and buffer figures are also simulated. WJH information is also not available in a virtual environment.

The switches in this demo run Cumulus Linux 5.5.1 and are preconfigured with distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model and [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Network-Virtualization/VXLAN-Active-Active-Mode/) to provide MLAG L2 redundancy on the ToR switches.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment. 

The servers run Ubuntu 18.04 and are preconfigured with a bond interface, static routing, and preset [iperf](https://iperf.fr/) scripts (based on bash) to simulate the TCP and UDP traffic.

<!-- AIR:page -->

## Demo Environment Access and FA Simulation

The topology and NetQ are preconfigured with all the needed parameters to use this demo. You only enable the simulated FA latency and buffer occupency data by running the `nvue.yml` ansible-playbook with the `netq-agent` tag.

Login the `oob-mgmt-server` using the default access credentials:
 - Username: ***ubuntu***
 - Password: ***nvidia***

***Note:*** *Once you first login, you must change the default password.*

Once you logged in, go to the `cumulus_ansible_modules` folder and run the `nvue.yml` playbook with the `netq-agent` tag:
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/                           
ubuntu@oob-mgmt-server:~$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts --tags netq-agent
```
To check out switch configuration, make changes or use NetQ CLI, you can access the switches via the `oob-mgmt-server` jump server,  the web integrated console or create an SSH service to access the `oob-mgmt-server` using any SSH client.  
For more information and step-by-step instructions, check out NVIDIA Air [Quick Start](https://docs.nvidia.com/networking-ethernet-software/guides/nvidia-air/Quick-Start/) guide.

Once you login to the `oob-mgmt-server`, you can access any device in the topology using its hostname.

Login to the servers using just the hostname - `ssh <hostname>` (all have the same username - `ubuntu`, which is identical to the `oob-mgmt-server` username).

Default server credentials are:  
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

## Demo Topology Information 

The topology consists of 8 switches and 6 servers. Each switch has MLAG, 3 VLANs (+VRR), VXLAN and BGP-EVPN configuration. Below you can find the IP addressing and VRF information for each switch/server. 

Servers are configured to access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.

**Note:** As `server01`, `server02`, `server04`, `server05` are in VRF `RED` and `server03`, `server06` are in VRF `BLUE`, they cannot communicate unless some kind of VRF leaking technology used. Thus, servers connectivity works only within the same VRF.

You can also monitor network IP addressing and Routing information in the UI or CLI. Check out the [Network Monitoring](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/) documentation for more information.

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
|           | lo            | default |          | 10.10.10.1/32  |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |
| leaf02    | vlan10        | RED     | 10       | 10.1.10.3/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.3/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.3/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            | default |          | 10.10.10.2/32  |
|           | vxlan-anycast |         |          | 10.0.1.12/32   |
| leaf03    | vlan10        | RED     | 10       | 10.1.10.4/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.4/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.4/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            | default |          | 10.10.10.3/32  |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |
| leaf04    | vlan10        | RED     | 10       | 10.1.10.5/24   |
|           | vlan10-v0     | RED     | 10       | 10.1.10.1/24   |
|           | vlan20        | RED     | 20       | 10.1.20.5/24   |
|           | vlan20-v0     | RED     | 20       | 10.1.20.1/24   |
|           | vlan30        | BLUE    | 30       | 10.1.30.5/24   |
|           | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24   |
|           | lo            | default |          | 10.10.10.4/32  |
|           | vxlan-anycast |         |          | 10.0.1.34/32   |
| spine01   | lo            |         |          | 10.10.10.101/32|
| spine02   | lo            |         |          | 10.10.10.102/32|
| spine03   | lo            |         |          | 10.10.10.103/32|
| spine04   | lo            |         |          | 10.10.10.104/32|


<!-- AIR:page -->

## Physical Connectivity

Access NetQ in AIR by pressing the `Launch NetQ` button in the AIR side menu.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/launch_netq.png)

Then, in the pop-up window, you will get your NetQ username and temporary password. Press on `LAUNCH` and enter your credentials to login into NetQ.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/launch_netq_user_pass.png)

***Note:*** *Once you first login, you must change the default password.*

In the workbench header, open the [Topology View](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/Topology-View/) to check out the fabric topology.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/topo.png)

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/topo_view.png)

You can hover over the various elements to view data about them.

<!-- AIR:page -->

## Traffic Flows Generation

Run the preset traffic generation scripts on the iperf-clients servers - `server01`, `server02`, and `server03`:

From `server01` generate TCP traffic to `server05` on  VRF `RED` by executing the predefined `traffic.sh` script
```bash
ubuntu@server01:~$ ./traffic.sh &
```
From `server02` generate UDP traffic to `server04` on VRF `RED` by executing the predefined `traffic.sh` script
```bash
ubuntu@server02:~$ ./traffic.sh &
```
From `server03` generate TCP traffic to `server06` on VRF `BLUE` by executing the predefined `traffic.sh` script
```bash
ubuntu@server03:~$ ./traffic.sh &
```
These bash scripts run iperf-client to start traffic streaming to the predefined ports on the iperf-servers: 
- `server04`: UDP port 22244
- `server05`: TCP port 11155
- `server06`: TCP port 33366

**Note:** If you want to generate your own traffic flows and create FA jobs for them, make sure to stop the iperf-servers and change the server port/settings.

## Flow Analysis Job Creation

 NetQ acquires all information from the NetQ Agent installed on the switch. But FA sets sampling rules on the switch and uses the default access profile to access it. The default credentials in the access profile are set to `cumulus/cumulus`. 
As this environment uses non-default credentials, you have to change them prior to running the FA job.

To change the default access profile, go to the NetQ main menu and select `Manage Switches` 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/manage_switches.png)

Then, press on `View profile` on the `Access profiles` card:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/view_profile.png)

Now, select the `Netq-Default` profile and press on the `Pencil` to edit it.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/edit_profile.png)

In the opened pop-up window, set the following credentials in the `Basic` authentication type and press `Update` to apply:

 - Username: ***cumulus***
 - Password: ***CumulusLinux!*** 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/apply_creds.png)

Check out the [Credentials and Profiles](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Configuration/Lifecycle-Management/Credential-Management/) documentation for more information.

Create a new FA job, Press the `Flow Analysis` button on the workbench and select `Create new flow analysis`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa.png)

On the next page, you can find application and monitoring parameters to create an FA job that matches the simulated traffic in this demo (you don't have to use all of them).

**Note:** NetQ supports only **one** FA job at a time. So before creating another job, let the running one complete or stop it manually. When a job is stopped, you get limited path information and details.

Here is an example of job configuration:

<!-- **Note:** For the sake of demonstrating FA in a virtual simulation environment, use VRF `default` for all jobs.   -->

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/app_params.png)

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/monitor_set.png)

Once the FA job is set, press `FINISH`. The FA job will start and its card will appear on the workbench 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_card.png)

While data is being analyzed, the card will update in real-time

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_card_1.png)

Hover over the job card and click on `view details` button to go the FA dashboard 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_card_2.png)

In the dashboard you will find all the details on the analyzed traffic flow

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_dash.png)

Check out the [Flow Analysis](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Flow-Analysis/) documentation to detailed information about all FA job dashboard elements.

<!-- AIR:page -->

## FA Jobs Parameters

Use the following FA jobs parameters to analyze the predefined traffic flow.

<!-- **Note:** For the sake of demonstrating FA in a virtual simulation environment, use VRF `default` for all jobs.   -->

`server01` to `server05` TCP traffic:

***Application Parameters:***
 - Source IP: *10.1.10.101*
 - Destination IP: *10.1.20.105* 
 - Source Port: *None*
 - Destination Port: 11155
 - Protocol: *TCP*
 - VRF: *RED*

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
 - VRF: *RED*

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
 - VRF: *BLUE*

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
3. Make sure you are on the `flow_air` branch:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git status | grep flow_air
On branch flow_air
Your branch is up to date with 'origin/flow_air'.
```
*In case you or on other branch, use the `git checkout` command to move the `flow_air` branch*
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
