<!-- AIR:tour -->

# NVIDIA Emulated ASIC 

This environment demonstrates the NVIDIA Emulated ASIC capabilities in NVIDIA Air. 

Air is a Data Center Digital Twin simulation platform where you can replicate your fabric to try and test configurations, ensure proper design before deployment, test automation, get familiar with new features, etc.

Today, using the Air platform, you can try out Spectrum ASIC hardware using the NVIDIA Emulated ASIC capability. In other words, you can access the NVIDIA Spectrum HW-specific features without owning physical switches. 

NVIDIA Emulated ASIC allows you to build your data center digital twin with lifelike Spectrum ASIC HW and the actual Cumulus Linux NOS on top. Now, you can create your network design using nearly realistic switches and not only the Cumulus VX software simulation. With Emulated ASICs, you can try actual configuration and validate its operations, run actual traffic flows and ensure the ASIC correctly handles them. And if it doesn't work as expected, you can adjust the software and hardware configuration as you would on an actual switch to create the network that best suits your needs. And all these before even going to production. 

This demo environment covers a few scenarios to showcase the added value of using NVIDIA Emulated ASIC.

- Control plane vs. Data plane
- Access-Lists ([ACL](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/System-Configuration/Netfilter-ACLs/))
- What Just Happened ([WJH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/Monitoring-and-Troubleshooting/Network-Troubleshooting/Mellanox-WJH/)) telemetry.

<!-- AIR:page -->

## Demo Environment and Access

The topology consists of 6 switches and 4 servers. The `leaf01` and `leaf02` switches are based on the Emulated ASIC capability, so they act as a real Spectrum switches. The others are VX based. All switches in this demo run Cumulus Linux 5.3.0. 

To provide fabric connectivity, it is preconfigured with the best practices of VXLAN/EVPN deplyment - distributed inter-VLAN routing using [EVPN symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) model and [VXLAN Active-Active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/VXLAN-Active-Active-Mode/) L2 ToR redundancy. 

***Note***: *This deployment type was chosen based on an arbitrary decision and doesn't affect any of the functionality of this demo. But to have it properly working, make sure not to change the configuration.* 

Besides the fabric underlay/overlay configuration, the ACL rules file is already placed in all leaf switches `policy.d/` folder. You will need to install it on the ACL scenario using the `cl-acltool`.

All servers run Ubuntu 18.04 and are preconfigured with a bond interface named `uplink`, IP addresses, and default gateway. On `server01` and `server02`, the hosts connected to the Emulated ASIC leafs, we placed a predefined bash script called `wjh.py`. You will use it to generate traffic for the WJH scenario.

The first two scenarios don’t require anything but the Cumulus Linux and the Ubuntu servers CLI. For the 3rd WJH scenario, you will use the Ubuntu servers CLI to generate traffic and the NetQ GUI to showcase the WJH dashboard.

To access the switches or Ubuntu servers CLI, use the jump server - `oob-mgmt-server`.

Use the default access credentials to login the `oob-mgmt-server`:
 - Username: ***ubuntu***
 - Password: ***nvidia***

***Note:*** *Once you first login, you must change the default password.*

You can also use the web-integrated console by pressing on the device name from the nodes list or by creating an SSH service to access the `oob-mgmt-server` using any SSH client.  
For more information and step-by-step instructions, check out the NVIDIA Air [Quick Start](https://docs.nvidia.com/networking-ethernet-software/guides/nvidia-air/Quick-Start/) guide.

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

# Control plane vs. Data plane

Switch ASIC handles traffic forwarding in its data plane based on the switching/routing control plane configuration. Thus, only control plane traffic (e.g. protocols control messages) should be handled by the switch CPU. 

Emulated ASIC in Air uses software emulation of HW to let you the feel of a real switch Spectrum chip for traffic forwarding with CL on top for the control plane decisions. So the network traffic will be forwarded in its data plane. On the other hand, VX switches are pure software simulations and don't have an ASIC underneath. Their control plane is also their data plane and all traffic forwarding is handled by the CPU.

In this scenario, you will see the difference between the Emulated ASIC and the VX data plane operation. We will use simple ICMP messages between two servers in the fabric and capture them using `tcpdump` on the leafs. The actual switches will not capture this traffic in their CPU as it’s handled by the HW (data plane). But the VX will, so we will see it in the tcpdump output.

Login to `server01` and send ping to `server03`;
```
ubuntu@server01:~$ ping 10.1.10.103
```
Use `tcpdump` to capture the ICMP traffic on the emulated switches - `leaf01` and `leaf02`, and the VX switches - `leaf03` and `leaf04`. Only the VX switches will show the ICMP traffic in the output. The captured packets may appear only on one of the switches depending on the server bond hashing.
```
cumulus@leaf01:mgmt:~$ sudo tcpdump -nni any icmp and host 10.1.10.103
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on any, link-type LINUX_SLL (Linux cooked), capture size 262144 bytes
```
```
cumulus@leaf03:mgmt:~$ sudo tcpdump -nni any icmp and host 10.1.10.103
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on any, link-type LINUX_SLL (Linux cooked), capture size 262144 bytes
1:06:18.462552 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 14, length 64
11:06:18.462609 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 14, length 64
11:06:18.462615 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 14, length 64
11:06:18.462552 ethertype IPv4, IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 14, length 64
11:06:18.462552 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 14, length 64
11:06:18.463512 IP 10.1.10.103 > 10.1.10.101: ICMP echo reply, id 7902, seq 14, length 64
11:06:18.463512 IP 10.1.10.103 > 10.1.10.101: ICMP echo reply, id 7902, seq 14, length 64
11:06:19.464223 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 15, length 64
11:06:19.464284 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 15, length 64
11:06:19.464290 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 15, length 64
11:06:19.464223 ethertype IPv4, IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 15, length 64
11:06:19.464223 IP 10.1.10.101 > 10.1.10.103: ICMP echo request, id 7902, seq 15, length 64
11:06:19.465363 IP 10.1.10.103 > 10.1.10.101: ICMP echo reply, id 7902, seq 15, length 64
11:06:19.465363 IP 10.1.10.103 > 10.1.10.101: ICMP echo reply, id 7902, seq 15, length 64
```

<!-- AIR:page -->

# Access-Lists

For access-lists to operate, they must be installed into the HW. Using the Emulated ASIC capability, you can now test your ACL rules in the simulation platform and ensure they answer your security needs.  

An ACL policy file with a single "deny ICMP" traffic rule (`-A FORWARD --in-interface swp+ -p icmp -j DROP`) was placed in all leaf switches `/acl/policy.d/` folder. 
Before applying this ACL to the HW, let’s check the ASIC resource utilization. As the Emulated ASIC acts as a real chip, we can examine its resources and their utilization using the `sudo cl-resource-query` command. 

Let's check the ACL resources on `leaf01` as an example:
```
cumulus@leaf01:mgmt:~$ sudo cl-resource-query | grep ACL
Ingress ACL entries:                    0
Egress ACL entries:                     0
ACL Regions:                            8,   2% of maximum value    400
ACL 18B Rules Key:                      2,   0% of maximum value   1232
ACL 36B Rules Key:                      0,   0% of maximum value    960
ACL 54B Rules Key:                      2,   0% of maximum value    512
Ingress ACL mac filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 filter table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 filter table:          0    18B : 0 36B : 0 54B : 0
Egress ACL mac filter table:            0    18B : 0 36B : 0 54B : 0
Egress ACL ipv4 filter table:           0    18B : 0 36B : 0 54B : 0
Egress ACL ipv6 filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 mangle table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 mangle table:          0    18B : 0 36B : 0 54B : 0
Egress ACL ipv4 mangle table:           0    18B : 0 36B : 0 54B : 0
Egress ACL ipv6 mangle table:           0    18B : 0 36B : 0 54B : 0
```
We can see that no ACL rules have been installed yet on the Ingress/Egress tables:
```
cumulus@leaf01:mgmt:~$ sudo cl-resource-query | grep ACL | grep table
Ingress ACL mac filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 filter table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 filter table:          0    18B : 0 36B : 0 54B : 0
Egress ACL mac filter table:            0    18B : 0 36B : 0 54B : 0
Egress ACL ipv4 filter table:           0    18B : 0 36B : 0 54B : 0
Egress ACL ipv6 filter table:           0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv4 mangle table:          0    18B : 0 36B : 0 54B : 0
Ingress ACL ipv6 mangle table:          0    18B : 0 36B : 0 54B : 0
Egress ACL ipv4 mangle table:           0    18B : 0 36B : 0 54B : 0
Egress ACL ipv6 mangle table:           0    18B : 0 36B : 0 54B : 0
```

**On VX switches, we don't have an underlying ASIC, so no HW resources are available. Thus, this command won't show anything** 

See `leaf03` as an example:
```
cumulus@leaf03:mgmt:~$ sudo cl-resource-query
[Errno 2] No such file or directory: '/cumulus/switchd/run/vlan/max_bridge_domains'
route table mode is not available
``` 

Now, use the `sudo cl-acltool -i` command on all leaf switches to install the rules file into the HW. 

See an example from `leaf01`: 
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
```
Check that all leaf switches have the deny ICMP rule installed using the `cl-acltool -L ip | grep icmp` command.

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

All leaf switches will show that the rule is installed in their iptables. But only the `leaf01` and `leaf02` switches will install this ACL into the HW.

Check the ACL resource utilization again on `leaf01` and `leaf02`:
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
We can see that one IPv4 ACL rule is installed on the Ingress filter table (iptables):
```
Ingress ACL ipv4 filter table:          1    18B : 1 36B : 0 54B : 0
```

Now, let's verify that this ACL works on the Emulated ASIC switches while not on the VX.

Login to `server01` and ping `server02`, `server03`, and `server04`. None of the servers will respond to the echo request as both `leaf01` and `leaf02` drops ICMP traffic.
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

Check the ACL counters on `leaf01` and `leaf02` to verify all echo request packets were droped.

***Note:*** *Drop distribution may differ depending on the uplink bond traffic distribution.*
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    6   612 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf02:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    3   306 DROP       icmp --  swp+   any     anywhere             anywhere
```

Now, send continuous ping from `server01` to `server02` and check that **RX_DRP** counters are increasing on `leaf01`/`leaf02` switch `swp1` and `bond1` ports:
```
ubuntu@server01:~$ ping 10.1.20.102 -i 0.2
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.

```
```
cumulus@leaf01:mgmt:~$ watch -cd -n 1 'net show counters | grep "Iface\|\<swp1\>\|bond1"'
Every 1.0s: net show counters | grep "Iface\|\<swp1\>\|bond1"                                                                             

Kernel Interface table
Iface             MTU    RX_OK    RX_ERR    RX_DRP    RX_OVR    TX_OK    TX_ERR    TX_DRP    TX_OVR  Flg
--------------  -----  -------  --------  --------  --------  -------  --------  --------  --------  -----
bond1            9000      202         0        23         0       90         0         0         0  BMmRU
swp1             9000      202         0        23         0       90         0         0         0  BMsRU
```

Stop the ping command on `server01` and clear ACL counters on `leaf01` and `leaf02` using the `sudo cl-acltool -Z ip` command: 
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

Login to `server03` and ping `server02`, `server01`, and `server04`. Only `server04` will respond to the echo requests as VX switches does not set the ACL to HW and don't drop packets. On both `leaf01` and `leaf02` we will see icmp drop.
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
But, on the emulated switches, we will see all ICMP packet drops. 
***Note:*** *Drop distribution may differ depending on the uplink bond traffic distribution.*
```
cumulus@leaf01:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    6   612 DROP       icmp --  swp+   any     anywhere             anywhere
```
```
cumulus@leaf02:mgmt:~$ sudo cl-acltool -L ip | grep icmp
    0     0 DROP       icmp --  swp+   any     anywhere             anywhere
```

<!-- AIR:page -->

# What-Just-Happened Telemetry

What-Just-Happened (WJH) is a unique Nvidia Spectrum ASIC telemetry capability that provides real-time visibility into network data-plane problems. It provides detailed and contextual telemetry information about hardware packet drops caused by switch standard operation, switching/routing misconfiguration, ACLs, physical factors, or even discards because of malformed packets, which sometimes even can indicate attacks on your network.

Using the Emulated ASICs in Air, you can test your actual traffic flows and check how the HW behaves, whether there are any issues in the data plane, unacceptable, or even unexpected packet drops. 

Run the preset `wjh.py` script on `server01` and `server02`. It will generate traffic that should be discareded by the Emulated `leaf01` and `leaf02` switches. 
***Note***: *We don’t simulate WJH events on VX switches as they don't have underlying HW, so WJH can't operate on them* 

Login to `server01` and `sefver02` and run the `wjh.py` script and let it run for a few minutes. 
```
ubuntu@server01:~$ sudo python wjh.py
```
```
ubuntu@server02:~$ sudo python wjh.py
```
While the traffic is running, check `leaf01` and `leaf02` counters using the `watch -cd -n 1 'net show counters | grep "Iface\|swp\|bond\|peerlink"'` command. You should see **RX_DRP** counters increasing on several ports.

Here is an example from `leaf01`
```
Iface             MTU    RX_OK    RX_ERR    RX_DRP    RX_OVR    TX_OK    TX_ERR    TX_DRP    TX_OVR  Flg
bond1            9000     2219         0      1504         0     2220         0         0         0  BMmRU
bond2            9000     2180         0      1465         0     3618         0         0         0  BMmRU
peerlink         9216     7977         0       101         0     4231         0         0         0  BMmRU
swp1             9000     2219         0      1504         0     2220         0         0         0  BMsRU
swp2             9000     2180         0      1465         0     3618         0         0         0  BMsRU
swp3             9216      582         0         6         0      582         0         0         0  BMRU
swp4             9216     1083         0         6         0      581         0         0         0  BMRU
swp5             9216     2614         0        13         0     1537         0         0         0  BMsRU
swp6             9216     5363         0        88         0     2694         0         0         0  BMsRU
```

Now, you can checkout the WJH events on the WJH dashboard in NetQ. Login into NetQ by pressing the `Launch NetQ` button in the Air side menu

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/launch_netq.png)

Then, in the pop-up window, you will get your NetQ username and temporary password. Press on `LAUNCH` and enter your credentials to login into NetQ

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/launch_netq_user_pass.png)

***Note:*** *Once you first login, you must change the default password.*

On the main NetQ workbench, you will see the WJH card. On the card, you should see the WJH events summary

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/wjh_card.png)

Open the WJH dashboard from the NetQ main menu

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/netq_menu.png)

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/wjh.png)

You can also expand the WJH card to open the dashboard

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/wjh_card_expand.png)

Explore the WJH events generated by the Emulated ASIC switches. Check out the [NetQ WJH documenation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-44/Manage-Configuration/Manage-Events-and-Notifications/Monitor-WJH-Events/) for more information.

![](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/simx_test/images/wjh_dashboard.png)

<!-- AIR:page -->

# Automation

If you want to make configuration changes or reapply all/partial original demo configuration without rebuilding the simulation, you can use the `nvue.yaml` playbook stored on the `oob-mgmt-server`. 

This playbook creates the NVUE `startup.yaml` file, which is the startup-configuration file of the switch. The servers get configured by this playbook as well.

1. Login to the `oob-mgmt-server`
2. Enter to the `cumulus_ansible_modules` folder:
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules/
```
3. Make sure you are on the `emulated_asic_demo` branch:
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git status | grep emulated_asic_demo
On branch emulated_asic_demo
Your branch is up to date with 'origin/emulated_asic_demo'.
```
*In case you or on other branch, use the `git checkout` command to move the `emulated_asic_demo` branch*
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules$ git checkout emulated_asic_demo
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
?cache=1