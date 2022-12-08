<!-- AIR:tour -->

# NVIDIA Emulated ASIC 

This environment demonstrates the NVIDIA-emulated ASIC capabilities in the AIR Data Center Digital Twin simulation platform.

Using AIR, you can emulate real Spectrum ASIC hardware with Cumulus Linux NOS on top. So now, you have the ability to access HW-specific features without owning physical switches. In other words, you can have a real data center to test your configuration before applying it to your physical deployemnt, run actual traffic flows and validated how they are handled by the ASIC and make the needed modifications to best suit your needs before going production.

This simulation environment covers a few scenarios to demonstrate the difference between NVIDIA Emulated ASIC, a real Spectrum chip with Cumulus Linux (CL) and simulated Cumulus Linux VX without underlying HW. 

The scenarios covered are:
- Control plane vs. Data plane
- Access-Lists ([ACL](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/System-Configuration/Netfilter-ACLs/))
- What Just Happened ([WJH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/Monitoring-and-Troubleshooting/Network-Troubleshooting/Mellanox-WJH/)) telemetry.

<!-- AIR:page -->

## Demo Environment and Access

The topology consists of 6 switches and 4 servers. `leaf01` and `leaf02` are emulated real Spectrum switches, the others are VX based. All switches in this demo run Cumulus Linux 5.3.0. 

To provide fabric connectivity, it is preconfigured with distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model and [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/VXLAN-Active-Active-Mode/) L2 ToR redundancy. 

***Note***: *Fabric underlay/overlay configuration doesn't affect this demo.* 

The ACL rules file already exists on all leaf switches. You will need to install it on the ACL scenario.

The servers run Ubuntu 18.04 and are preconfigured with a bond interface named `uplink`, IP addresses and default gateway. There are also predefined bash scripts on all servers to generate traffic for the WJH scenario.

To run the first two scenarios, you will use Cumulus Linux and the Ubuntu servers CLI. For the 3rd, WJH scenario, you will use the Ubuntu servers CLI and the NetQ GUI.
The environment is preconfigured with all the needed elements, so you don't need to add/change anything. Just follow the instructions of the demo. 

To access the switches or Ubuntu servers CLI, use the jump server - `oob-mgmt-server`.

Use the default access credentials to login the `oob-mgmt-server`:
 - Username: ***ubuntu***
 - Password: ***nvidia***

***Note:*** *Once you first login, you must change the default password.*

You can also use the web-integrated console by pressing on the device name from the nodes list or by creating an SSH service to access the `oob-mgmt-server` using any SSH client.  
For more information and step-by-step instructions, check out the NVIDIA Air [Quick](https://docs.nvidia.com/networking-ethernet-software/guides/nvidia-air/Quick-Start/) Start](https://docs.nvidia.com/networking-ethernet-software/guides/nvidia-air/Quick-Start/) guide.

Once you login to the `oob-mgmt-server`, you can access any device in the topology using its hostname.

Login to the servers using just the hostname - `ssh <hostname>` (all have the same username - `ubuntu`, which is identical to the `oob-mgmt-server` username).

Default server credentials are:  
 - Username: ***ubuntu***
 - Password: ***nvidia*** 

```bash
ubuntu@oob-mgmt-server:~$ ssh server01
```
Login to the switches using `cumulus` username - `ssh cumulus@<hostname>`. To ease the access, `cumulus` username was set to passwordless authentication from the `oob-mgmt-server`. 

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
```

<!-- AIR:page -->

## Demo Topology Information 


Each switch has MLAG, 3 VLANs (+VRR), VXLAN and BGP-EVPN configuration. Below you can find the IP addressing and VRF information for each switch/server. 

Servers are configured to access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.

**Note:** As `server01`, `server02`, `server04`, `server05` are in VRF `RED` and `server03`, `server06` are in VRF `BLUE`, they cannot communicate unless some kind of VRF leaking technology used. Thus, servers connectivity works only within the same VRF.

You can also monitor network IP addressing and Routing information in the UI or CLI. Check out [Monitor Internet Protocol Service](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Monitor-Operations/Monitor-Network-Layer-Protocols/Monitor-the-IP-Service/) documentation for more information.

__Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__ |
| --------- | ------------- | ------- | -------- | ---------------|
| server01  | uplink        | RED     | 10       | 10.1.10.101/24 |
| server02  | uplink        | RED     | 20       | 10.1.20.102/24 |
| server03  | uplink        | RED     | 10       | 10.1.10.103/24 |
| server04  | uplink        | RED     | 20       | 10.1.20.104/24 |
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


<!-- AIR:page -->

# Demo Scenarios

## Control plane vs. Data plane

Switch ASIC handles traffic forwarding in its data plane based on the switching/routing control plane configuration. Thus, only control plane traffic (e.g. protocols control messages) should be handled by the switch CPU. 

Emulated ASIC in AIR, uses a real switch Spectrum chip for traffic forwarding with CL on top for the control plane decisions. It will send network traffic in its data plane. VX switches, on the other hand, don't an ASIC underneeth and they are purely CL software simulation.

In this scenario, you will see the difference between the emulated switch and the VX node. We will do that by using simple ICMP messages between two servers in the fabric and capturing these messages using `tcpdump`. The real switch will not capture traffic handled by the HW (data plane). But the VX switch will use its CPU to forward it as its control plane is also the data plane, so we will see it in the tcpdump output.

Login to `server01` and send ping to `server03`;
```
ubuntu@server01:~$ ping 10.1.10.103
```
Use `tcpdump` to capture the ICMP traffic on both `leaf01` and `leaf03` switches:
```
cumulus@leaf01:mgmt:~$ sudo tcpdump -nni any icmp and host 10.1.20.104
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on any, link-type LINUX_SLL (Linux cooked), capture size 262144 bytes
```
```
cumulus@leaf03:mgmt:~$ sudo tcpdump -nni any icmp and host 10.1.20.104
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on any, link-type LINUX_SLL (Linux cooked), capture size 262144 bytes
16:59:56.243228 IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243228 ethertype IPv4, IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243228 IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243228 IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243305 IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243307 ethertype IPv4, IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243314 IP 10.1.10.101 > 10.1.20.104: ICMP echo request, id 12542, seq 57, length 64
16:59:56.243622 IP 10.1.20.104 > 10.1.10.101: ICMP echo reply, id 12542, seq 57, length 64
16:59:56.243622 IP 10.1.20.104 > 10.1.10.101: ICMP echo reply, id 12542, seq 57, length 64
```

## Access-Lists

All leaf switches, both VX and SIMX-based switches are preset with an ACL rule that denies ICMP traffic and set on all switch interfaces (deny icmp any any).

Check the rule added to the policy rules in the switch using the `cl-acltool`.

Emulated ASIC switches:
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf02:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
VX switches:
```
cumulus@leaf03:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf04:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
On emulated ASIC, we have real chip resources that we can utilize, to check resource utilization, you can use the `sudo cl-resource-query` command. 
Check the ACL resource utilization on `leaf01` and `leaf02` (one of them shown here):
```
cumulus@leaf01:mgmt:~$ sudo cl-resource-query | grep ACL
Ingress ACL entries:                    1
Egress ACL entries:                     0
ACL Regions:                            8,   2% of maximum value    400
ACL 18B Rules Key:                      4,   0% of maximum value   1232
ACL 36B Rules Key:                      0,   0% of maximum value    960
ACL 54B Rules Key:                      1,   0% of maximum value    512
Ingress ACL mac filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 filter table:          1    18B : 1 36B : 0 54B : 0
Ingress ACL ipv6 filter table:          0    18B : 0 36B : 0 54B : 0
Egress ACL mac filter table:            0    18B : 0 36B : 0 54B : 0
Egress ACL ipv4 filter table:           0    18B : 0 36B : 0 54B : 0
Egress ACL ipv6 filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 mangle table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 mangle table:          0    18B : 0 36B : 0 54B : 0
Egress ACL ipv4 mangle table:           0    18B : 0 36B : 0 54B : 0
Egress ACL ipv6 mangle table:           0    18B : 0 36B : 0 54B : 0
```
We can see that there is one IPv4 ACL installed in the ingress filter table of the ASIC.
```
Ingress ACL ipv4 filter table:          1    18B : 1 36B : 0 54B : 0
```
Flush the ACL rules on `leaf01` and check that ACL resources freed:
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -F ip
Flushing rules
done.
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
cumulus@leaf01:mgmt:~$ sudo cl-resource-query | grep Ingress
Ingress ACL entries:                    0
Ingress ACL mac filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 filter table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 filter table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 mangle table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 mangle table:          0    18B : 0 36B : 0 54B : 0
Ingress PBR ipv4 filter table:          0    18B : 0 36B : 0 54B : 0
Ingress PBR ipv6 filter table:          0    18B : 0 36B : 0 54B : 0
```
Install it back using the `sudo cl-acltool -i` command:
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -i
Reading rule file /etc/cumulus/acl/policy.d/00control_plane.rules ...
Processing rules in file /etc/cumulus/acl/policy.d/00control_plane.rules ...
Reading rule file /etc/cumulus/acl/policy.d/10test.rules ...
Processing rules in file /etc/cumulus/acl/policy.d/10test.rules ...
Reading rule file /etc/cumulus/acl/policy.d/50_nvue.rules ...
Processing rules in file /etc/cumulus/acl/policy.d/50_nvue.rules ...
Reading rule file /etc/cumulus/acl/policy.d/99control_plane_catch_all.rules ...
Processing rules in file /etc/cumulus/acl/policy.d/99control_plane_catch_all.rules ...
Installing acl policy
done.
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
On VX switches, we don't have real HW resources. Thus, this command won't show anything. 
See `leaf03` as example:
```
cumulus@leaf03:mgmt:~$ sudo cl-resource-query
[Errno 2] No such file or directory: '/cumulus/switchd/run/vlan/max_bridge_domains'
route table mode is not available
``` 

Now, let's verify that the ACL rule is working on the real switches while it is not on VX.


Login to `server01` and ping `server02`, `server03`, and `server04`. None of the servers will respond to the echo request as both `leaf01` and `leaf02` drops icmp traffic.
```
ubuntu@server01:~$ for srv in {10.103,20.102,20.104} ; do ping 10.1.${srv} -c 3; done
PING 10.1.10.103 (10.1.10.103) 56(84) bytes of data.

--- 10.1.10.103 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2020ms

PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2029ms

PING 10.1.20.104 (10.1.20.104) 56(84) bytes of data.

--- 10.1.20.104 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2029ms
```
Check the ACL counters on `leaf01` and `leaf02` to verify all (9) echo request packets were droped. Drop distribution may be different in your environemt as it depends on `server01` traffic distribution:
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    6   612 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf02:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    3   306 DROP       icmp --  swp+   any     anywhere             anywhere
```
Clear all ACL counters on `leaf01` and `leaf02` using `sudo cl-acltool -Z ip` command:
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -Z ip
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf02:mgmt:~$ sudo cl-acltool -Z ip
cumulus@leaf02:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
Now, send continuous ping from `server01` to `server02` and check switch counters for ingress drops on port `swp1`/`bond1` (RX_DRP):
```
ubuntu@server01:~$ ping 10.1.20.102 -i 0.2
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
```
```
Every 1.0s: net show counters                                                                                                                   leaf01: Wed Dec  7 16:46:55 2022

Kernel Interface table
Iface             MTU    RX_OK    RX_ERR    RX_DRP    RX_OVR    TX_OK    TX_ERR    TX_DRP    TX_OVR  Flg
--------------  -----  -------  --------  --------  --------  -------  --------  --------  --------  -----
...
...
bond1            9000      202         0        23         0       90         0         0         0  BMmRU
...
swp1             9000      202         0        23         0       90         0         0         0  BMsRU
...
...
```
Stop the ping command on `server01` and clear all ACL counters again using the `sudo cl-acltool -Z ip` command. 

Login to `server03` and ping `server02`, `server01`, and `server04`. Only `server04` will respond to the echo requests as VX switches does not set the ACL to HW. On both `leaf01` and `leaf02` we will see icmp drop.
```
ubuntu@server03:~$ for srv in {10.101,20.102,20.104} ; do ping 10.1.${srv} -c 3; done
PING 10.1.10.101 (10.1.10.101) 56(84) bytes of data.

--- 10.1.10.101 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2025ms

PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2030ms

PING 10.1.20.104 (10.1.20.104) 56(84) bytes of data.
64 bytes from 10.1.20.104: icmp_seq=1 ttl=63 time=0.966 ms
64 bytes from 10.1.20.104: icmp_seq=2 ttl=63 time=1.04 ms
64 bytes from 10.1.20.104: icmp_seq=3 ttl=63 time=0.865 ms

--- 10.1.20.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 0.865/0.957/1.042/0.080 ms
```
Check the ACL counters on `leaf03` and `leaf04`, all will still show `0` drops:
```
cumulus@leaf03:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf04:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```
But, on the emulated switches, we will see all (6) ICMP packet drops. Drop distribution may be different in your environemt as it depends on fabric traffic distribution:
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    6   612 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf02:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```

## What-Just-Happened Telemetry

What-Just-Happened (WJH) is is a unique Nvidia Spectrum ASIC telemetry capability that provides real-time visibility into network data-plane problems. It provides detailed and contextual telemetry information about hardware packet drops which could be caused by switch switching/routing misconfiguration, ACLs, physical factors or even discards as a result of malformed packets which can indicate attaks.

In AIR, using the emulated ASICs, you can test your real traffic flows and check how the HW behaves, are there any issues in the data plane, unacceptible or unexpected packet drops. 

Use the preset `wjh.sh` script on servers `server01` and `server02`. It will generate traffic that should be discareded by the emulated `leaf01` and `leaf02` switches. Then, you can see these WJH events in the NetQ WJH dashboard.

***Note***: *As VX switches don't have underlying HW, WJH can't operated on them* 

Login to `server01` and `sefver02` and run the `wjh.sh` script
```
ubuntu@server01:~$ ./wjh.sh
```
```
ubuntu@server02:~$ ./wjh.sh
```
Check `leaf01` and `leaf02` counters using the `watch -n 1 -d "net show counters"` command. You should see `RX_DRP` counters increasing.
Here is an example from `leaf01`
```
Iface             MTU    RX_OK    RX_ERR    RX_DRP    RX_OVR    TX_OK    TX_ERR    TX_DRP    TX_OVR  Flg
--------------  -----  -------  --------  --------  --------  -------  --------  --------  --------  -----
...
bond1            9000     2219         0      1504         0     2220         0         0         0  BMmRU
bond2            9000     2180         0      1465         0     3618         0         0         0  BMmRU
...
...
peerlink         9216     7977         0       101         0     4231         0         0         0  BMmRU
...
...
swp1             9000     2219         0      1504         0     2220         0         0         0  BMsRU
swp2             9000     2180         0      1465         0     3618         0         0         0  BMsRU
swp3             9216      582         0         6         0      582         0         0         0  BMRU
swp4             9216     1083         0         6         0      581         0         0         0  BMRU
swp5             9216     2614         0        13         0     1537         0         0         0  BMsRU
swp6             9216     5363         0        88         0     2694         0         0         0  BMsRU
...
...
```
Login into NetQ to check the WJH dashbaord. To access NetQ in AIR, press the `Launch NetQ` button in the AIR side menu.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/launch_netq.png)

Then, in the pop-up window, you will get your NetQ username and temporary password. Press on `LAUNCH` and enter your credentials to login into NetQ.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/launch_netq_user_pass.png)

***Note:*** *Once you first login, you must change the default password.*

















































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

To create a new FA job, Press the `Flow Analysis` button on the workbench and select `Create new flow analysis`:

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa.png)

On the next page, you can find application and monitoring parameters to create an FA job that matches the simulated traffic in this demo (you don't have to use all of them).

**Note:** NetQ supports only **one** FA job at a time. So before creating another job, let the running one complete or stop it manually. When a job is stopped, you get limited path information and details.

Here is an example of job configuration:

**Note:** For the sake of demonstrating FA in a virtual simulation environment, use VRF `default` for all jobs.  

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/app_params.png)

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/monitor_set.png)

**Note:** NetQ acquires all information from the NetQ Agent installed on the switch. But FA sets sampling rules on the switch, so you have to specify the basic credentials first. If you didn't set the credentials prior to running the FA job, you will be asked to set them when the first job is created.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/sw_access_creds.png)

Use the default switches credentials:  
 - Username: ***cumulus***
 - Password: ***CumulusLinux!*** 

Check out [Manage Switch Credentials](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Manage-Configuration/Provision-Network-and-Devices/Switch-Lifecycle-Management/Credential-Management/) documentation for more information.

Once the FA job is set, press `FINISH`. The FA job will start and its card will appear on the workbench 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_card.png)

While data is being analyzed, the card will update in real-time

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_card_1.png)

Hover over the job card and click on `view details` button to go the FA dashboard 

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_card_2.png)

In the dashboard you will find all the details on the analyzed traffic flow

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/flow_air/images/fa_dash.png)

Check out [Flow Analysis](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-42/Validate-Operations/Flow-Analysis/) documentation to detailed information about all FA job dashboard elements.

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
?cache=12