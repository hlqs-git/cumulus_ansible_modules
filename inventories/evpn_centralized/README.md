# EVPN Centralized Routing Inventory

This repository holds the best-practice configuration for deployment of the [EVPN Centralized Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#centralized-routing) with SVI as default gateways on the border leaf switches. In this demo, we demonstrate the [EVPN Centralized Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Configuration-Examples/#evpn-centralized-routing) configuration using the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/).

When using the EVPN centralized routing model, only a specific VTEP is set as the default gateway of a particular subnet within the EVPN fabric. In most cases, an active-active pair of VTEPs is set as the default gateway with an anycast IP and MAC addresses for each subnet to provide redundancy.  

When a host in a particular subnet wants to communicate with a host in another subnet, its traffic must go through the default gateway VTEP(s). The traffic is bridged from the ingress VTEP (ToR) to the default gateways VTEP over the corresponding VXLAN tunnel, decapsulated on the gateway VTEP, routed to the destination subnet, and bridged again using the new VXLAN tunnel to the destination host VTEP.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtualized environment.

## Features and Services

This repo includes the configuration of the following features and services:
 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) L2 server redundancy 
 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundancy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * [Graceful-Restart](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-3/Border-Gateway-Protocol-BGP/Optional-BGP-Configuration/#graceful-bgp-restart)
 * [BFD](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-3/Bidirectional-Forwarding-Detection-BFD/)
 * Management and default [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [EVPN Centralized Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#centralized-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service

## Demo Topology Information 

### Devices

The sample topology consists of 10 switches running Cumulus Linux 5.9.4, 8 Ubuntu servers and 2 firewalls (Ubuntu).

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

## Automation

### Ansible

To configure the topology to EVPN centralized inter-subnet routing make sure to start the Cumulus Linux Reference Topology.<br>
Then follow the below steps from a shell session on the ansible server (`oob-mgmt-server` if in NVIDIA Air)

1) Clone the `cumulus_ansible_modules` repo into `Cumulus-Linux-demo` folder:
```
ubuntu@server:~$ git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules /home/ubuntu/Cumulus-Linux-demo
```

2) Navigate to the `evpn_demo_nvue_5.x` branch:
```bash
ubuntu@server:~$ cd Cumulus-Linux-demo/
ubuntu@server:~/Cumulus-Linux-demo$ git checkout evpn_demo_nvue_5.x
```

3) Test ansible server and topology devices connectivity using the ansible `ping` module:
```bash
ubuntu@server:~/Cumulus-Linux-demo$ ansible pod1 -i inventories/evpn_centralized/hosts -m ping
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

3) Run `nvue.yaml` ansible playbook to deploy the demo on the fabric:
```bash
ubuntu@server:~/Cumulus-Linux-demo$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_centralized/hosts --diff
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in the `config/` folder of the inventory 
```bash
ubuntu@server:~/Cumulus-Linux-demo$ cd inventories/evpn_centralized/config
```

## Network Configuration and Connectivity Validation

### Device Access

To enable device login using its hostname, you need to set its IP address in the ansible server `etc/hosts` file. 

e.g.
```bash
192.168.200.2 spine01
192.168.200.3 spine02
192.168.200.4 spine03
192.168.200.5 spine04
192.168.200.6 leaf01
192.168.200.7 leaf02
192.168.200.8 leaf03
192.168.200.9 leaf04
192.168.200.10 server01
192.168.200.11 server02
192.168.200.12 server03
192.168.200.13 server04
192.168.200.14 server05
192.168.200.15 server06
192.168.200.16 border01
192.168.200.17 border02
192.168.200.18 server07
192.168.200.19 server08
192.168.200.20 fw1
192.168.200.21 fw2
192.168.200.250 netq-ts
```

Login to the servers and firewalls using `ubuntu` username - `ssh ubuntu@<hostname>` or `ssh ubuntu@<ip-address>`.

Default server credentials are:<br> 
Username: ***ubuntu***<br>
Password: ***nvidia*** 
```bash
ubuntu@server:~$ ssh ubuntu@server01
```
Login to the switches using `cumulus` username - `ssh cumulus@<hostname>` or `ssh cumulus@<ip-address>`.

Default switches credentials are:<br> 
Username: ***cumulus***<br>
Password: ***Cumu1usLinux!*** 
```bash
ubuntu@server:~$ ssh cumulus@leaf01
```

## Connectivity and Configuration Validation 

### Server to Server Connectivity

As `server01`, `server02`, `server04`, and `server05` are in VRF `RED` and `server03`, and `server06` are in VRF `BLUE`, they cannot communicate unless some kind of VRF leaking technology is used (you can use the fw for that). Thus, server connectivity works only within the same VRF.

Log into `server01`:
```bash
ubuntu@server:~$ ssh ubuntu@server01
ubuntu@server01's password:
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-200-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Tue Mar 14 11:23:47 UTC 2023

  System load:  0.0               Processes:             94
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
Last login: Tue Mar 14 10:17:23 2023 from 192.168.200.1
ubuntu@server01:~$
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

### Switches Configuration

Although Cumulus Linux 5.9.4 uses NVUE `configuration` commands, still not all `show` commands were implemented. Thus, as for now, to verify switch configuration, present states and get information, you can use the old NCLU `show` commands. In future Cumulus releases, NCLU `show` commands will no longer be available and will be replaced with the new NVUE commands.

In the verification steps below, we use the combination of NVUE, Linux and NCLU commands. We present all outputs on `leaf01`. As the border leaves are the default gateway VTEPs, they will host the SVI (and VRR) as subnets gateway which is advertised using the `nv set evpn route-advertise default-gateway on` command. 

**Note:** Only the unique configuration related to the border leaf will be shown on `border01` as a reference.

Login to `leaf01`:
```bash
ubuntu@server:~$ ssh cumulus@leaf01
####################################################################################
#  Welcome to NVIDIA Cumulus VX (TM) 5.9.4                                            #
#  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
#  for experiencing, testing and prototyping NVIDIA Cumulus' latest technology.     #
#  For any questions or technical support, visit our community site at:             #
#  https://www.nvidia.com/en-us/support                                             #
#####################################################################################
Linux leaf01 5.10.0-cl-1-amd64 #1 SMP Debian 5.10.179-1+cl5.9.4u25 (2023-08-04) x86_64
#####################################################################################
#                     You are successfully logged in to: leaf01                     #
#####################################################################################
Last login: Wed Sep 20 13:04:53 2023 from 192.168.200.1
cumulus@leaf01:mgmt:~$
```

Check switch `applied` configuration (running-config):
```bash
cumulus@leaf01:mgmt:~$ nv config show
- header:
    model: VX
    nvue-api-version: nvue_v1
    rev-id: 1.0
    version: Cumulus Linux 5.9.4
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
          #  Welcome to NVIDIA Cumulus VX (TM) 5.9.4                                            #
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
#  Welcome to NVIDIA Cumulus VX (TM) 5.9.4                                            #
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

To view the startup-configuration, you can print the `startup.yaml` file by `cat /etc/nvue.d/startup.yaml`.

**Note:** NVUE is a declarative CLI that allows you to handle switch configuration as a regular Git repository. It uses a Git-based configuration engine to enable commit, revert, branch, stash and diff behaviors. Check out the [Configuration Management Commands](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/#configuration-management-commands) for more information.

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
  [counters]     peerlink
  [counters]     vxlan48
  [port]         bond1
  [port]         bond2
  [port]         bond3
  [port]         peerlink
  [port]         vxlan48
[vlan]           10           10
[vlan]           20           20
[vlan]           30           30
[mdb]
[port]           bond1
[port]           bond2
[port]           bond3
[port]           peerlink
[port]           vxlan48
[router-port]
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
peer-ip         fe80::4ab0:2dff:fe8e:4901  linklocal
priority        1000                       1000
[backup]        10.10.10.2                 10.10.10.2
anycast-ip      10.0.1.12
backup-active   True
backup-reason
local-id        48:b0:2d:85:8a:81
local-role      primary
peer-alive      True
peer-id         48:b0:2d:8e:49:01
peer-interface  peerlink.4094
peer-priority   1000
peer-role       secondary
```

Verify MLAG interfaces state:
```bash
cumulus@leaf01:mgmt:~$ net show clag
The peer is alive
     Our Priority, ID, and Role: 1000 48:b0:2d:85:8a:81 primary
    Peer Priority, ID, and Role: 1000 48:b0:2d:8e:49:01 secondary
          Peer Interface and IP: peerlink.4094 fe80::4ab0:2dff:fe8e:4901 (linklocal)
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
cumulus@border01:mgmt:~$ net show clag
The peer is alive
     Our Priority, ID, and Role: 1000 48:b0:2d:97:2d:15 primary
    Peer Priority, ID, and Role: 32768 48:b0:2d:e7:55:bb secondary
          Peer Interface and IP: peerlink.4094 fe80::4ab0:2dff:fee7:55bb (linklocal)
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
bridge-stp              on                         on                         -
bridge-type             vlan-aware                 vlan-aware                 -
clag-pkg-version        1.6.0-cl5.9.4u15           1.6.0-cl5.9.4u15           -
clag-protocol-version   1.6.1                      1.6.1                      -
peer-ip                 fe80::4ab0:2dff:fe8e:4901  fe80::4ab0:2dff:fe8e:4901  -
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
           lacp-partner-mac  48:b0:2d:08:a1:65  48:b0:2d:08:a1:65  -
           master            br_default         NOT-SYNCED         -
           mtu               9216               9216               -
           native-vlan       10                 10                 -
           vlan-id           10                 10                 -
bond2      bridge-learning   yes                yes                -
           clag-id           2                  2                  -
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -
           lacp-partner-mac  48:b0:2d:b4:29:0f  48:b0:2d:b4:29:0f  -
           master            br_default         NOT-SYNCED         -
           mtu               9216               9216               -
           native-vlan       20                 20                 -
           vlan-id           20                 20                 -
bond3      bridge-learning   yes                yes                -
           clag-id           3                  3                  -
           lacp-actor-mac    44:38:39:be:ef:aa  44:38:39:be:ef:aa  -
           lacp-partner-mac  48:b0:2d:86:54:56  48:b0:2d:86:54:56  -
           master            br_default         NOT-SYNCED         -
           mtu               9216               9216               -
           native-vlan       30                 30                 -
           vlan-id           30                 30                 -
vxlan48    master            br_default         NOT-SYNCED         -
           vlan              10, 20, 30         10, 20, 30         -
           vni               10, 20, 30         10, 20, 30         -
           vxlan-intf        vxlan48            vxlan48            -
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
On any MLAG configuration change, Cumulus Linux automatically validates the corresponding parameters on both MLAG peers and takes action based on the type of conflict it sees. For every conflict, the `/var/log/clagd.log` file records a log message. For more information about MLAG consistency-checker and other MLAG validations, check out the [MLAG Troubleshooting](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/#troubleshooting) section in Cumulus Linux documentation.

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

Verify BGP peerings (IPv4 and EVPN AF):
```bash
cumulus@leaf01:mgmt:~$  nv show vrf default router bgp neighbor

AS - Remote Autonomous System, Afi-Safi - Address family, PfxSent - Transmitted
prefix counter, PfxRcvd - Recieved prefix counter

Neighbor       AS     State        Uptime    ResetTime  MsgRcvd  MsgSent  Afi-Safi      PfxSent  PfxRcvd
-------------  -----  -----------  --------  ---------  -------  -------  ------------  -------  -------
peerlink.4094  65102  established  00:40:14  2423000    962      962      ipv4-unicast  16       15
                                                                          l2vpn-evpn    72       60
swp51          65100  established  00:40:13  2423000    920      931      ipv4-unicast  16       11
                                                                          l2vpn-evpn    72       60
swp52          65100  established  00:40:19  2423000    949      967      ipv4-unicast  16       11
                                                                          l2vpn-evpn    72       60
swp53          65100  established  00:40:19  2423000    949      967      ipv4-unicast  16       11
                                                                          l2vpn-evpn    72       60
swp54          65100  established  00:40:13  2423000    928      931      ipv4-unicast  16       11
                                                                          l2vpn-evpn    72       60
cumulus@leaf01:mgmt:~$ net show bgp summary
show bgp ipv4 unicast summary
=============================
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 21
RIB entries 31, using 5952 bytes of memory
Peers 5, using 99 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       981       981        0    0    0 00:41:09           15       16 N/A
spine01(swp51)        4      65100       938       949        0    0    0 00:41:08           11       16 N/A
spine02(swp52)        4      65100       967       985        0    0    0 00:41:14           11       16 N/A
spine03(swp53)        4      65100       967       985        0    0    0 00:41:14           11       16 N/A
spine04(swp54)        4      65100       946       949        0    0    0 00:41:08           11       16 N/A

Total number of neighbors 5


show bgp ipv6 unicast summary
=============================
% No BGP neighbors found in VRF default


show bgp l2vpn evpn summary
===========================
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 0
RIB entries 35, using 6720 bytes of memory
Peers 5, using 99 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
leaf02(peerlink.4094) 4      65102       981       981        0    0    0 00:41:09           60       72 N/A
spine01(swp51)        4      65100       938       949        0    0    0 00:41:08           60       72 N/A
spine02(swp52)        4      65100       967       985        0    0    0 00:41:14           60       72 N/A
spine03(swp53)        4      65100       967       985        0    0    0 00:41:14           60       72 N/A
spine04(swp54)        4      65100       946       949        0    0    0 00:41:08           60       72 N/A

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
host-count         6
local-vtep         10.0.1.12
mac-count          9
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
host-count         6
local-vtep         10.0.1.12
mac-count          9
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
host-count         6
local-vtep         10.0.1.12
mac-count          9
remote-vtep-count  2
tenant-vrf         default
vlan               30
vxlan-interface    vxlan48
```
Or using the NCLU commands:
```bash
cumulus@leaf01:mgmt:~$ net show bgp evpn vni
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
cumulus@leaf01:mgmt:~$ net show evpn vni
VNI        Type VxLAN IF              # MACs   # ARPs   # Remote VTEPs  Tenant VRF
10         L2   vxlan48               9        6        2               default
30         L2   vxlan48               9        6        2               default
20         L2   vxlan48               9        6        2               default
cumulus@leaf01:mgmt:~$ nv show evpn vni

NumMacs - Number of MACs (local and remote) known for this VNI, NumArps - Number
of ARPs (IPv4 and IPv6, local and remote) known for this VNI
, NumRemVteps - Number of Remote Vteps

VNI  NumMacs  NumArps  NumRemVteps  TenantVrf
---  -------  -------  -----------  ---------
10   9        6        2            default
20   9        6        2            default
30   9        6        2            default
```


Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  age   bridge-domain  entry-type    interface   last-update  MAC address        remote-dst  src-vni  vlan
--------  ----  -------------  ------------  ----------  -----------  -----------------  ----------  -------  ----
1         2689  br_default     permanent     peerlink    2689         48:b0:2d:85:8a:81
2         100   br_default                   bond1       2560         4a:b0:2d:08:a1:65                       10
3         7     br_default                   bond1       2560         4a:b0:2d:ec:a0:02                       10
4         73    br_default                   bond1       126          48:b0:2d:08:a1:65                       10
5         2689  br_default     permanent     bond1       2689         48:b0:2d:86:f6:7b
6         2560  br_default     extern_learn  vxlan48     2560         4a:b0:2d:98:8c:05                       10
7         2560  br_default     extern_learn  vxlan48     2560         4a:b0:2d:4a:d8:37                       10
8         2560  br_default     extern_learn  vxlan48     2560         4a:b0:2d:ac:44:79                       20
9         2560  br_default     extern_learn  vxlan48     2560         4a:b0:2d:cd:c9:02                       20
10        2560  br_default     extern_learn  vxlan48     2560         4a:b0:2d:3a:c8:20                       30
11        2560  br_default     extern_learn  vxlan48     2560         4a:b0:2d:af:68:ee                       30
12        2563  br_default     extern_learn  vxlan48     2563         48:b0:2d:4a:d8:37                       10
13        2563  br_default     extern_learn  vxlan48     2563         48:b0:2d:cd:c9:02                       20
14        2563  br_default     extern_learn  vxlan48     2563         48:b0:2d:af:68:ee                       30
15        2675  br_default     static        vxlan48     156          44:38:39:33:01:0d                       10
16        2675  br_default     static        vxlan48     73           44:38:39:33:01:0c                       10
17        2678  br_default     static        vxlan48     855          00:00:00:00:00:10                       10
18        2675  br_default     static        vxlan48     74           44:38:39:33:01:0d                       30
19        2675  br_default     static        vxlan48     139          44:38:39:33:01:0c                       30
20        2678  br_default     static        vxlan48     863          00:00:00:00:00:30                       30
21        2675  br_default     static        vxlan48     2675         44:38:39:33:01:0d                       20
22        2675  br_default     static        vxlan48     57           44:38:39:33:01:0c                       20
23        2678  br_default     static        vxlan48     2678         00:00:00:00:00:20                       20
24        2689  br_default     permanent     vxlan48     2689         82:39:ed:5d:c6:ce
25        2675                 static        vxlan48     74           44:38:39:33:01:0d  10.0.1.255  30
26        2560                 extern_learn  vxlan48     2560         4a:b0:2d:af:68:ee  10.0.1.34   30
27        2563                 extern_learn  vxlan48     2563         48:b0:2d:af:68:ee  10.0.1.34   30
28        2675                 static        vxlan48     73           44:38:39:33:01:0c  10.0.1.255  10
29        2560                 extern_learn  vxlan48     2560         4a:b0:2d:3a:c8:20  10.0.1.34   30
30        2678                 static        vxlan48     855          00:00:00:00:00:10  10.0.1.255  10
31        2560                 extern_learn  vxlan48     2560         4a:b0:2d:4a:d8:37  10.0.1.34   10
32        2563                 extern_learn  vxlan48     2563         48:b0:2d:4a:d8:37  10.0.1.34   10
33        2678                 static        vxlan48     863          00:00:00:00:00:30  10.0.1.255  30
34        2678                 static        vxlan48     2678         00:00:00:00:00:20  10.0.1.255  20
35        2678                 permanent     vxlan48     723          00:00:00:00:00:00  10.0.1.34   10
36        2678                 permanent     vxlan48     723          00:00:00:00:00:00  10.0.1.255  10
37        2675                 static        vxlan48     156          44:38:39:33:01:0d  10.0.1.255  10
38        2560                 extern_learn  vxlan48     2560         4a:b0:2d:ac:44:79  10.0.1.34   20
39        2560                 extern_learn  vxlan48     2560         4a:b0:2d:98:8c:05  10.0.1.34   10
40        2675                 static        vxlan48     139          44:38:39:33:01:0c  10.0.1.255  30
41        2675                 static        vxlan48     57           44:38:39:33:01:0c  10.0.1.255  20
42        2675                 static        vxlan48     2678         44:38:39:33:01:0d  10.0.1.255  20
43        2678                 permanent     vxlan48     2678         00:00:00:00:00:00  10.0.1.34   20
44        2678                 permanent     vxlan48     2678         00:00:00:00:00:00  10.0.1.255  20
45        2560                 extern_learn  vxlan48     2560         4a:b0:2d:cd:c9:02  10.0.1.34   20
46        2563                 extern_learn  vxlan48     2563         48:b0:2d:cd:c9:02  10.0.1.34   20
47        2678                 permanent     vxlan48     854          00:00:00:00:00:00  10.0.1.34   30
48        2678                 permanent     vxlan48     854          00:00:00:00:00:00  10.0.1.255  30
49        100   br_default                   bond2       2560         4a:b0:2d:b4:29:0f                       20
50        7     br_default                   bond2       2560         4a:b0:2d:71:77:d0                       20
51        57    br_default                   bond2       158          48:b0:2d:b4:29:0f                       20
52        2689  br_default     permanent     bond2       2689         48:b0:2d:23:b3:0b
53        74    br_default                   bond3       142          48:b0:2d:86:54:56                       30
54        100   br_default                   bond3       2552         4a:b0:2d:86:54:56                       30
55        7     br_default                   bond3       2559         4a:b0:2d:a5:f4:be                       30
56        2689  br_default     permanent     bond3       2689         48:b0:2d:99:39:f0
57        2689  br_default     permanent     br_default  2689         44:38:39:22:01:0b                       1
58        2689  br_default     permanent     br_default  2689         44:38:39:22:01:0b


```
```bash
cumulus@border01:mgmt:~$ nv show bridge domain br_default mac-table
entry-id  age   bridge-domain  entry-type    interface   last-update  MAC address        remote-dst  src-vni  vlan
--------  ----  -------------  ------------  ----------  -----------  -----------------  ----------  -------  ----
1         2717  br_default     static        peerlink    2717         44:38:39:33:01:0d                       30
2         2717  br_default     static        peerlink    2717         44:38:39:33:01:0d                       20
3         2717  br_default     static        peerlink    2717         44:38:39:33:01:0d                       10
4         2724  br_default     permanent     peerlink    2724         48:b0:2d:97:2d:15                       1
5         2724  br_default     permanent     peerlink    2724         48:b0:2d:97:2d:15
6         2571  br_default     extern_learn  vxlan48     2571         48:b0:2d:86:54:56                       30
7         2588  br_default     extern_learn  vxlan48     2588         4a:b0:2d:86:54:56                       30
8         2595  br_default     extern_learn  vxlan48     2595         4a:b0:2d:a5:f4:be                       30
9         2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:b4:29:0f                       20
10        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:71:77:d0                       20
11        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:98:8c:05                       10
12        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:4a:d8:37                       10
13        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:ec:a0:02                       10
14        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:08:a1:65                       10
15        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:ac:44:79                       20
16        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:cd:c9:02                       20
17        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:3a:c8:20                       30
18        2596  br_default     extern_learn  vxlan48     2596         4a:b0:2d:af:68:ee                       30
19        2599  br_default     extern_learn  vxlan48     2599         48:b0:2d:b4:29:0f                       20
20        2599  br_default     extern_learn  vxlan48     2599         48:b0:2d:4a:d8:37                       10
21        2599  br_default     extern_learn  vxlan48     2599         48:b0:2d:08:a1:65                       10
22        2599  br_default     extern_learn  vxlan48     2599         48:b0:2d:cd:c9:02                       20
23        2599  br_default     extern_learn  vxlan48     2599         48:b0:2d:af:68:ee                       30
24        2724  br_default     permanent     vxlan48     2724         7e:ed:60:56:a2:23
25        2596                 extern_learn  vxlan48     2596         4a:b0:2d:98:8c:05  10.0.1.34   10
26        2596                 extern_learn  vxlan48     2596         4a:b0:2d:3a:c8:20  10.0.1.34   30
27        2595                 extern_learn  vxlan48     2595         4a:b0:2d:a5:f4:be  10.0.1.12   30
28        2596                 extern_learn  vxlan48     2596         4a:b0:2d:ac:44:79  10.0.1.34   20
29        2596                 extern_learn  vxlan48     2596         4a:b0:2d:71:77:d0  10.0.1.12   20
30        2712                 permanent     vxlan48     60           00:00:00:00:00:00  10.0.1.12   20
31        2712                 permanent     vxlan48     60           00:00:00:00:00:00  10.0.1.34   20
32        2571                 extern_learn  vxlan48     178          48:b0:2d:86:54:56  10.0.1.12   30
33        2588                 extern_learn  vxlan48     2588         4a:b0:2d:86:54:56  10.0.1.12   30
34        2596                 extern_learn  vxlan48     2596         4a:b0:2d:ec:a0:02  10.0.1.12   10
35        2596                 extern_learn  vxlan48     2596         4a:b0:2d:4a:d8:37  10.0.1.34   10
36        2596                 extern_learn  vxlan48     2596         4a:b0:2d:cd:c9:02  10.0.1.34   20
37        2599                 extern_learn  vxlan48     145          48:b0:2d:4a:d8:37  10.0.1.34   10
38        2599                 extern_learn  vxlan48     211          48:b0:2d:cd:c9:02  10.0.1.34   20
39        2596                 extern_learn  vxlan48     2596         4a:b0:2d:08:a1:65  10.0.1.12   10
40        2599                 extern_learn  vxlan48     162          48:b0:2d:08:a1:65  10.0.1.12   10
41        2596                 extern_learn  vxlan48     2596         4a:b0:2d:af:68:ee  10.0.1.34   30
42        2599                 extern_learn  vxlan48     129          48:b0:2d:af:68:ee  10.0.1.34   30
43        2712                 permanent     vxlan48     44           00:00:00:00:00:00  10.0.1.12   30
44        2712                 permanent     vxlan48     44           00:00:00:00:00:00  10.0.1.34   30
45        2712                 permanent     vxlan48     110          00:00:00:00:00:00  10.0.1.12   10
46        2712                 permanent     vxlan48     110          00:00:00:00:00:00  10.0.1.34   10
47        2596                 extern_learn  vxlan48     2596         4a:b0:2d:b4:29:0f  10.0.1.12   20
48        2599                 extern_learn  vxlan48     195          48:b0:2d:b4:29:0f  10.0.1.12   20
49                             permanent     br_default               00:00:00:00:00:10
50                             permanent     br_default               00:00:00:00:00:20
51                             permanent     br_default               00:00:00:00:00:30
52        2722  br_default     permanent     br_default  2722         00:00:00:00:00:30                       30
53        2723  br_default     permanent     br_default  2723         44:38:39:33:01:0c                       30
54        2723  br_default     permanent     br_default  2723         00:00:00:00:00:20                       20
55        2723  br_default     permanent     br_default  2723         44:38:39:33:01:0c                       20
56        2723  br_default     permanent     br_default  2723         00:00:00:00:00:10                       10
57        2724  br_default     permanent     br_default  2724         44:38:39:33:01:0c                       10
58        2724  br_default     permanent     br_default  2724         44:38:39:33:01:0c                       1
59        2724  br_default     permanent     br_default  2724         44:38:39:33:01:0c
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
cumulus@leaf01:mgmt:~$ net show route vrf default ipv4
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

C>* 10.0.1.12/32 is directly connected, lo, 00:46:22
B>* 10.0.1.34/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:20
  *                     via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:20
  *                     via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:20
  *                     via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:20
B>* 10.0.1.255/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:20
B>* 10.1.10.0/24 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:21
B>* 10.1.20.0/24 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:21
B>* 10.1.30.0/24 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:21
  *                     via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:21
C>* 10.10.10.1/32 is directly connected, lo, 00:46:33
B>* 10.10.10.2/32 [20/0] via fe80::4ab0:2dff:fe8e:4901, peerlink.4094, weight 1, 00:46:23
B>* 10.10.10.3/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:20
B>* 10.10.10.4/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:20
  *                      via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:20
B>* 10.10.10.63/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:20
  *                       via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:20
  *                       via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:20
  *                       via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:20
B>* 10.10.10.64/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:21
  *                       via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:21
  *                       via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:21
  *                       via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:21
B>* 10.10.10.101/32 [20/0] via fe80::4ab0:2dff:fea7:a54b, swp51, weight 1, 00:46:21
B>* 10.10.10.102/32 [20/0] via fe80::4ab0:2dff:fe24:b499, swp52, weight 1, 00:46:28
B>* 10.10.10.103/32 [20/0] via fe80::4ab0:2dff:fe38:55af, swp53, weight 1, 00:46:28
B>* 10.10.10.104/32 [20/0] via fe80::4ab0:2dff:fe68:6183, swp54, weight 1, 00:46:21
...
```
```bash
cumulus@border01:mgmt:~$ net show route vrf default ipv4
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, A - Babel, D - SHARP, F - PBR, f - OpenFabric,
       Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

B>* 10.0.1.12/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:18
  *                     via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:18
  *                     via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:18
  *                     via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:18
B>* 10.0.1.34/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:17
  *                     via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:17
  *                     via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:17
  *                     via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:17
C>* 10.0.1.255/32 is directly connected, lo, 00:47:09
C   10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 00:47:13
C>* 10.1.10.0/24 is directly connected, vlan10, 00:47:13
C   10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 00:47:13
C>* 10.1.20.0/24 is directly connected, vlan20, 00:47:13
C   10.1.30.0/24 [0/1024] is directly connected, vlan30-v0, 00:47:13
C>* 10.1.30.0/24 is directly connected, vlan30, 00:47:13
B>* 10.10.10.1/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:18
  *                      via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:18
  *                      via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:18
  *                      via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:18
B>* 10.10.10.2/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:18
  *                      via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:18
  *                      via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:18
  *                      via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:18
B>* 10.10.10.3/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:17
  *                      via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:17
  *                      via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:17
  *                      via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:17
B>* 10.10.10.4/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:17
  *                      via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:17
  *                      via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:17
  *                      via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:17
C>* 10.10.10.63/32 is directly connected, lo, 00:47:28
B>* 10.10.10.64/32 [20/0] via fe80::4ab0:2dff:fee7:55bb, peerlink.4094, weight 1, 00:47:19
B>* 10.10.10.101/32 [20/0] via fe80::4ab0:2dff:fe0a:3e13, swp51, weight 1, 00:47:18
B>* 10.10.10.102/32 [20/0] via fe80::4ab0:2dff:fede:6085, swp52, weight 1, 00:47:23
B>* 10.10.10.103/32 [20/0] via fe80::4ab0:2dff:fe4e:9fbb, swp53, weight 1, 00:47:22
B>* 10.10.10.104/32 [20/0] via fe80::4ab0:2dff:fe51:a809, swp54, weight 1, 00:47:18
```


Verify that MAC addresses of the remote server and the gateway are being populated into EVPN (only VNI 10 is shown for reference):

**Note:** The MAC addresses could be different in your simulation. Choose one of the remote MACs for the EVPN routes in the next command. In our example we used `4a:b0:2d:4a:d8:37`.

```bash
cumulus@leaf01:mgmt:~$ nv show evpn vni 10 mac 
                                                                                 
LocMobSeq - local mobility sequence, RemMobSeq - remote mobility sequence,
RemoteVtep - Remote Vtep address, Esi - Remote Esi

MAC address        Type    State  LocMobSeq  RemMobSeq  Interface  RemoteVtep  Esi
-----------------  ------  -----  ---------  ---------  ---------  ----------  ---
00:00:00:00:00:10  local          0          0          vlan10-v0
4a:b0:2d:4a:d8:37  remote         0          0                     10.0.1.34
4a:b0:2d:08:a1:65  remote         0          0                     10.0.1.12
4a:b0:2d:98:8c:05  remote         0          0                     10.0.1.34
4a:b0:2d:ec:a0:02  remote         0          0                     10.0.1.12
44:38:39:33:01:0c  local          0          0          vlan10
44:38:39:33:01:0d  local          0          0          peerlink
48:b0:2d:4a:d8:37  remote         1          0                     10.0.1.34
48:b0:2d:08:a1:65  remote         1          0                     10.0.1.12 
```
```bash
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn route type 2 | grep 4a:b0:2d:4a:d8:37
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.3:4
*> [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.3:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.4:4
*> [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.4:4
*  [2]:[0]:[48]:[4a:b0:2d:4a:d8:37] RD 10.10.10.4:4
```
```bash
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn route type 2 | grep 00:00:00:00:00:10
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:2
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:2
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.63:2
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[32]:[10.1.10.1] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*> [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
*  [2]:[0]:[48]:[00:00:00:00:00:10]:[128]:[fe80::200:ff:fe00:10] RD 10.10.10.64:4
```

### SNMP 

Run `snmpget` from the management `server` for the switch `hostname` and `version` MIBs:
```bash
ubuntu@server:~$ snmpget -v2c -c public 192.168.200.6 iso.3.6.1.2.1.1.5.0
iso.3.6.1.2.1.1.5.0 = STRING: "leaf01"
```
```bash
ubuntu@server:~$ snmpget -v2c -c public 192.168.200.6 iso.3.6.1.2.1.1.1.0
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.9.4 (Linux Kernel 5.10.179-1+cl5.9.4u25)"
```
You can examine all MIBs by running `snmpwalk` command:
```bash
ubuntu@server:~$ snmpwalk -v2c -c public 192.168.200.6 | head
iso.3.6.1.2.1.1.1.0 = STRING: "Cumulus-Linux 5.9.4 (Linux Kernel 5.10.179-1+cl5.9.4u25)"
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
Check out all Cumulus-supported [MIBs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Supported-MIBs/).  

You can use MIB names instead of OIDs, which greatly improves the readability of the snmpd.conf file. You enable this by installing the `snmp-mibs-downloader`, which downloads SNMP MIBs to the switch before enabling traps. Check out the [MIB to OID Translation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP-Traps/#enable-mib-to-oid-translation) tool for more information.

### Syslog

Check that the switches send Syslog messages to the Syslog server (ansible-server):
```bash
ubuntu@oob-mgmt-server:~$ sudo cat /var/log/syslog | grep 192.168.200.6
Sep 20 12:47:25 oob-mgmt-server dhcpd[2352]: DHCPOFFER on 192.168.200.6 to 44:38:39:22:01:01 via eth1
Sep 20 12:47:25 oob-mgmt-server dhcpd[2352]: DHCPREQUEST for 192.168.200.6 (192.168.200.1) from 44:38:39:22:01:01 via eth1
Sep 20 12:47:25 oob-mgmt-server dhcpd[2352]: DHCPACK on 192.168.200.6 to 44:38:39:22:01:01 via eth1

```
Cumulus Linux sends logs through `rsyslog`, which writes them to files in the local `/var/log` directory. There are default rules in the `/etc/rsyslog.d/` directory such as `10-rules.conf`, `20-clagd.conf`, `22-linkstate.conf` and more. Check out [Syslog documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-59/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) for more information.
For Syslog server configuration, you can check out the [RSyslog official documentation](https://www.rsyslog.com/doc/master/).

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

**Note:** Depending on AIR platform usage, in some cases, you will see that NetQ agents are in a "rotten" state or have no information on the outputs below. If so, wait a few minutes (or much longer) to let NetQ get operational and collect all information and try again. 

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
