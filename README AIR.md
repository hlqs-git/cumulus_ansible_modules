# NVIDIA NetQ Flow-Analysis

This environment demostrated NetQ [Flow Analysis](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Validate-Operations/Flow-Analysis/) feature.

NetQ Flow Analysis (FA) allows you to analyze active traffic flows of a specific application running in the network. It samples TCP or UDP data on every NVIDIA Spectrum switch running Cumulus Linux (CL) 5.0 and above. It then provides hop-by-hop latency and buffer utilization statistics across all paths that the traffic takes from host A to host B.

In addition, FA monitors What Just Happened ([WJH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Monitoring-and-Troubleshooting/Network-Troubleshooting/Mellanox-WJH/)) events and records any drops related to the analyzed flow. 

FA can function both in geenfeild and brownfeild deployments. It can analyze paths with an unsupported switch in them (e.g. spine). Unsupported switch could be NVIDIA Spectrum with an older CL version, SONiC or even other vendor. If the traffic flow takes path with two consecutive unsupported switches, FA will analyze the path up to them and stop.

In this demo, we simulate TCP and UDP traffic flows between servers. The traffic is sent over a leaf-spine topology via different paths so that you can examine those paths discovered by FA, including the avarage latency and buffer utilization. 

*NOTE:* As this demo runs on a virtual environment using Cumulus VX, latency and buffer figures are also simulated.

The switches in this demo run Cumulus Linux 5.1.0 and are preconfigured with distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model and [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/VXLAN-Active-Active-Mode/) to provide MLAG L2 redundancy on the ToR switches.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.
The servers run Ubuntu 18.04 and preconfigured with a bond interface, static routing, and preset [scapy](https://scapy.net/) scripts (based on bash) to simulate the TCP and UDP traffic.

<!-- AIR:page -->

## Demo Topology Information 

The topology consist of 8 switches and 6 servers. Each switch has MLAG, 3 VLANs (+VRR), VXLAN and BGP-EVPN configuration. Below you can find the IP addressing and VRF information for each switch/server. Servers are configured for access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.

You can also monitor network IP addressing and Routing information in the UI or CLI. Check out [Monitor Internet Protocol Service](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Monitor-Operations/Monitor-Network-Layer-Protocols/Monitor-the-IP-Service/) documentation for more information.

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

### Physical Connectivity

In the workbench header, open the [Topology View](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Monitor-Operations/Monitor-Using-Topology-View/) to check out the fabric topology.

![](images/topo.png)

![](images/topo_view.png)

 You can hover over the various elements to view data about them.

<!-- AIR:page -->

## Demo Environment Access

The topology and NetQ are preconfigured with all needed parameters to use this demo. All you need is to access NetQ in AIR by pressing `Launch NetQ` button in AIR side menu.

![](images/launch_netq.png)

Then, in the pop-up window, you will get your NetQ username and temporary password. Press on `LAUNCH` and enter your credentials to login into NetQ.

***Note:*** *Once you first login, you must change the default password.*

![](images/launch_netq_user_pass.png)

In case you want to check out switch configuration, make changes or use NetQ CLI, you can access the switches via the jump server - `oob-mgmt-server`.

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

## Traffic Flows

All servers were pre-installed with `iperf` traffic generator to create TCP and UDP flows between servers. 

From `server01` generate TCP traffic to `server05` on  VRF `RED` by executing the pre-defined `traffic.sh` script
```bash

```
From `server02` generate UDP traffic to `server04` on VRF `RED` by executing the pre-defined `traffic.sh` script
```bash

```
From `server03` generate TCP traffic to `server06` on VRF `BLUE` by executing the pre-defined `traffic.sh` script
```bash

```

In addition, if you want to generate traffic flows of your own and create FA jobs for them, `scapy` traffic generator is installed on all servers.  


**Note:** As `server01`, `server02`, `server04`, `server05` are in VRF `RED` and `server03`, `server06` are in VRF `BLUE`, they cannot communicate unless some kind of VRF leaking technology used. Thus, servers connectivity works only within the same VRF.

## NetQ Flow Analysis

To create a new FA job, Press on the `Flow Analysis` button on the workbench and select `Create new flow analysis`:

![](images/fa.png)

Below you can find application and monitoring parameters to create FA job that matches the simulated traffic in this demo (you don't have to use all of them).

**Note:** NetQ can run only **one** FA job at a time. So if you have a running job, stop or wait for it to finish before creating a new one.

e.g.

![](images/app_params.png)

![](images/monitor_set.png)

**Note:** If you didn't set switch access credentials prior running FA job, you will be asked to set them after you configure the first one.

![](images/sw_access_creds.png)

Use the default switches credentials:  
 - Username: ***cumulus***
 - Password: ***CumulusLinux!*** 

Check out [Manage Switch Credentials](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Manage-Configuration/Provision-Network-and-Devices/Switch-Lifecycle-Management/Credential-Management/) documentation for more information.

Once you press `FINISH`, the FA job card will appear on the workbench

![](images/fa_card.png)

#### FA Jobs Parameters

`server01` to `server05` TCP traffic:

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

`server02` to `server04` UDP traffic:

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

`server03` to `server06` traffic:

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





This branch contains Ansible automation to configure different EVPN demo scenarios using NVUE on Cumulus Linux 5.0 and above.

[![Pipeline](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/badges/master/pipeline.svg)](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/pipelines?scope=branches)
[![License](https://img.shields.io/badge/License-Apache%202.0-83389B.svg)](https://opensource.org/licenses/Apache-2.0)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Slack Status](https://img.shields.io/badge/Slack-2800+-F1446F)](https://slack.cumulusnetworks.com)
[![Code of Conduct](https://img.shields.io/badge/Contributing-Code%20of%20Conduct-1EB5BD)](https://docs.cumulusnetworks.com/contributor-guide/#contributor-covenant-code-of-conduct)

<img src="https://www.ansible.com/hubfs/2016_Images/Assets/Ansible-Mark-Large-RGB-BlackOutline.png" height="150" title="Ansible" align="right" /> 
<img src="https://gitlab.com/cumulus-consulting/goldenturtle/cldemo2/-/raw/master/documentation/images/cumulus-logo.svg" height="150" title="NVIDIA" align="right" />

This repository creates the NVUE `startup.yaml` file, which is the startup-configuration file of the switch. Thus, creating several switch configuration files is not necessary anymore. 

You can still use the configuration files from the [cumulus_ansible_modules](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/master) `master` branch.<br> 
But, be aware that once you apply NVUE commands on the switch, NVUE takes over the configuration files, erases them, and applies a new configuration based on the `startup.yaml`. 

## Switch Configuration Modules

This EVPN demo repository uses the following configuration modules to configure a Cumulus Linux Switch:

- [NVIDIA Cumulus Linux Roles](#NVIDIA-cumulus-linux-roles)
  * [Roles](#roles)
    + [nvue](roles/nvue/README.md)
    + [snmp](roles/snmp/README.md)
    + [ssh](roles/ssh/README.md)
    + [tacacs_client](roles/tacacs_client/README.md)
    + [backup](roles/backup/README.md)

Note: When creating these demo environments, the main playbook uses the [tacacs_server](roles/tacacs_server/README.md) role to install TACACS+ Server on the Ansible server.

## Server Configuration Modules

This EVPN demo repository uses the following configuration modules to configure a the Ubuntu servers for traffic testing:

- [NVIDIA Cumulus Linux Roles](#NVIDIA-cumulus-linux-roles)
  * [Roles](#roles)
    + [servers](roles/servers/README.md)
    + [backup](roles/backup/README.md)
    + [motd](roles/motd/README.md)
    + [ssh](roles/ssh/README.md)

## How to Use

Included in this repository are 4 different demos each with their own inventories:
* [EVPN Centralized](inventories/evpn_centralized) - [work in progress]
* [EVPN L2Only](inventories/evpn_l2only) - [work in progress]
* [EVPN Symmetric](inventories/evpn_symmetric)
* [EVPN Multihoming](inventories/evpn_mh) - [work in progress]

Run the `nvue.yaml` playbook with the `ansible-playbook` command and specify the desired inventory `hosts` file using the `-i` flag:
```bash
ubuntu@server:~$ cd cumulus_ansible_modules-nvue/
ubuntu@server:~/cumulus_ansible_modules-nvue$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts 
```

## Requirements

* NVIDIA Cumulus Linux Version
  ```bash
  cumulus@leaf01:mgmt:~$ nv show system
            operational          applied  description
  --------  -------------------  -------  ------------------------------
  hostname  leaf01               leaf01   Static hostname for the switch
  build     Cumulus Linux 5.1.0           system build version
  uptime    1 day, 0:34:26                system uptime
  timezone  Etc/UTC              Etc/UTC  system time zone
  ```
  or
  ```bash
  cumulus@leaf01:mgmt:~$ net show version
  NCLU_VERSION=1.0-cl5.1.0u8
  DISTRIB_ID="Cumulus Linux"
  DISTRIB_RELEASE=5.1.0
  DISTRIB_DESCRIPTION="Cumulus Linux 5.1.0"
  ```

* Ansible Version
  ```bash
  ubuntu@server:~/cumulus_ansible_modules-nvue$ ansible --version
  ansible 2.9.27
    config file = /home/ubuntu/cumulus_ansible_modules-nvue/ansible.cfg
    configured module search path = [u'/home/ubuntu/.ansible/plugins/modules', u'/usr/share/ansible/plugins/modules']
    ansible python module location = /usr/lib/python2.7/dist-packages/ansible
    executable location = /usr/bin/ansible
    python version = 2.7.17 (default, Mar 18 2022, 13:21:42) [GCC 7.5.0]
  ```
* Ubuntu Version
  ```bash
  ubuntu@server:~/cumulus_ansible_modules-nvue$ cat /etc/lsb-release
  DISTRIB_ID=Ubuntu
  DISTRIB_RELEASE=18.04
  DISTRIB_CODENAME=bionic
  DISTRIB_DESCRIPTION="Ubuntu 18.04.6 LTS"
  ```
