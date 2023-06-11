# NVUE Role

Configures the switches by [rendering](/roles/nvue/templates/features/nvue.j2) a single `startup.yaml` used by [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/), pushing it to the switch `/etc/nvue.d/` folder and applying it. The `startup.yaml` file is the switch startup-configuration. </br>

The following features and services are configured using the NVUE role:
  - [Management network (eth0) IP address and default route](/roles/nvue/templates/features/eth0.j2) 
  - [Switchports with IP addresses](/roles/nvue/templates/features/swp.j2)
  - [BGP](/roles/nvue/templates/features/bgp.j2)
  - [Global Adaptive Routing](/roles/nvue/templates/features/bgp.j2)
  - [Switchports Adaptive Routing](/roles/nvue/templates/features/swp.j2)
  - [RoCE](/roles/nvue/templates/features/roce.j2)
  - [Loopback IP address](/roles/nvue/templates/features/loopback.j2)
  - [DNS servers](/roles/nvue/templates/features/services.j2)
  - [NTP servers](/roles/nvue/templates/features/ntp_switch.j2)
  - [Timezone](/roles/nvue/templates/features/nvue.j2)
  - [Syslog server](/roles/nvue/templates/features/syslog.j2)
  - [Hostname](/roles/nvue/templates/features/nvue.j2)
  - [MOTD (pre and post-login)](/roles/nvue/templates/features/message.j2)
  - [SNMP Configuration](/roles/nvue/templates/snmp_server.j2)

## Example 

```bash
cumulus@leaf-su01-tr01:mgmt:~$ nv config show -o commands
nv set interface eth0 ip address 192.168.200.2/24
nv set interface eth0 ip vrf mgmt
nv set interface eth0 type eth
nv set interface lo ip address 10.10.10.1/32
nv set interface lo type loopback
nv set interface swp1 ip address 10.0.0.1/31
nv set interface swp1-64 link state up
nv set interface swp1-64 router adaptive-routing enable on
nv set interface swp1-64 type swp
nv set interface swp2 ip address 10.0.0.3/31
nv set interface swp3 ip address 10.0.0.17/31
nv set interface swp4 ip address 10.0.0.19/31
nv set interface swp5 ip address 10.0.0.33/31
nv set interface swp6 ip address 10.0.0.35/31
nv set interface swp7 ip address 10.0.0.49/31
nv set interface swp8 ip address 10.0.0.51/31
nv set interface swp9 ip address 10.0.0.65/31
nv set interface swp10 ip address 10.0.0.67/31
nv set interface swp11 ip address 10.0.0.81/31
nv set interface swp12 ip address 10.0.0.83/31
nv set interface swp13 ip address 10.0.0.97/31
nv set interface swp14 ip address 10.0.0.99/31
nv set interface swp15 ip address 10.0.0.113/31
nv set interface swp16 ip address 10.0.0.115/31
nv set interface swp17 ip address 10.0.0.129/31
nv set interface swp18 ip address 10.0.0.131/31
nv set interface swp19 ip address 10.0.0.145/31
nv set interface swp20 ip address 10.0.0.147/31
nv set interface swp21 ip address 10.0.0.161/31
nv set interface swp22 ip address 10.0.0.163/31
nv set interface swp23 ip address 10.0.0.177/31
nv set interface swp24 ip address 10.0.0.179/31
nv set interface swp25 ip address 10.0.0.193/31
nv set interface swp26 ip address 10.0.0.195/31
nv set interface swp27 ip address 10.0.0.209/31
nv set interface swp28 ip address 10.0.0.211/31
nv set interface swp29 ip address 10.0.0.225/31
nv set interface swp30 ip address 10.0.0.227/31
nv set interface swp31 ip address 10.0.0.241/31
nv set interface swp32 ip address 10.0.0.243/31
nv set qos roce enable on
nv set router adaptive-routing enable on
nv set router bgp enable on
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
nv set system hostname leaf-su01-tr01
nv set system message post-login '#####################################################################################
#                     You are successfully logged in to: leaf-su01-tr01                     #
#####################################################################################'
nv set system message pre-login '#####################################################################################
#  Welcome to NVIDIA Cumulus VX (TM) 5.4                                            #
#  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
#  for experiencing, testing and prototyping NVIDIA Cumulus'"'"' latest technology.     #
#  For any questions or technical support, visit our community site at:             #
#  https://www.nvidia.com/en-us/support                                             #
#####################################################################################'
nv set system timezone Etc/UTC
nv set vrf default router bgp address-family ipv4-unicast enable on
nv set vrf default router bgp address-family ipv4-unicast redistribute connected enable on
nv set vrf default router bgp autonomous-system 65101
nv set vrf default router bgp enable on
nv set vrf default router bgp neighbor swp33 peer-group underlay
nv set vrf default router bgp neighbor swp33 type unnumbered
nv set vrf default router bgp neighbor swp34 peer-group underlay
nv set vrf default router bgp neighbor swp34 type unnumbered
nv set vrf default router bgp neighbor swp35 peer-group underlay
nv set vrf default router bgp neighbor swp35 type unnumbered
nv set vrf default router bgp neighbor swp36 peer-group underlay
nv set vrf default router bgp neighbor swp36 type unnumbered
nv set vrf default router bgp neighbor swp37 peer-group underlay
nv set vrf default router bgp neighbor swp37 type unnumbered
nv set vrf default router bgp neighbor swp38 peer-group underlay
nv set vrf default router bgp neighbor swp38 type unnumbered
nv set vrf default router bgp neighbor swp39 peer-group underlay
nv set vrf default router bgp neighbor swp39 type unnumbered
nv set vrf default router bgp neighbor swp40 peer-group underlay
nv set vrf default router bgp neighbor swp40 type unnumbered
nv set vrf default router bgp neighbor swp41 peer-group underlay
nv set vrf default router bgp neighbor swp41 type unnumbered
nv set vrf default router bgp neighbor swp42 peer-group underlay
nv set vrf default router bgp neighbor swp42 type unnumbered
nv set vrf default router bgp neighbor swp43 peer-group underlay
nv set vrf default router bgp neighbor swp43 type unnumbered
nv set vrf default router bgp neighbor swp44 peer-group underlay
nv set vrf default router bgp neighbor swp44 type unnumbered
nv set vrf default router bgp neighbor swp45 peer-group underlay
nv set vrf default router bgp neighbor swp45 type unnumbered
nv set vrf default router bgp neighbor swp46 peer-group underlay
nv set vrf default router bgp neighbor swp46 type unnumbered
nv set vrf default router bgp neighbor swp47 peer-group underlay
nv set vrf default router bgp neighbor swp47 type unnumbered
nv set vrf default router bgp neighbor swp48 peer-group underlay
nv set vrf default router bgp neighbor swp48 type unnumbered
nv set vrf default router bgp neighbor swp49 peer-group underlay
nv set vrf default router bgp neighbor swp49 type unnumbered
nv set vrf default router bgp neighbor swp50 peer-group underlay
nv set vrf default router bgp neighbor swp50 type unnumbered
nv set vrf default router bgp neighbor swp51 peer-group underlay
nv set vrf default router bgp neighbor swp51 type unnumbered
nv set vrf default router bgp neighbor swp52 peer-group underlay
nv set vrf default router bgp neighbor swp52 type unnumbered
nv set vrf default router bgp neighbor swp53 peer-group underlay
nv set vrf default router bgp neighbor swp53 type unnumbered
nv set vrf default router bgp neighbor swp54 peer-group underlay
nv set vrf default router bgp neighbor swp54 type unnumbered
nv set vrf default router bgp neighbor swp55 peer-group underlay
nv set vrf default router bgp neighbor swp55 type unnumbered
nv set vrf default router bgp neighbor swp56 peer-group underlay
nv set vrf default router bgp neighbor swp56 type unnumbered
nv set vrf default router bgp neighbor swp57 peer-group underlay
nv set vrf default router bgp neighbor swp57 type unnumbered
nv set vrf default router bgp neighbor swp58 peer-group underlay
nv set vrf default router bgp neighbor swp58 type unnumbered
nv set vrf default router bgp neighbor swp59 peer-group underlay
nv set vrf default router bgp neighbor swp59 type unnumbered
nv set vrf default router bgp neighbor swp60 peer-group underlay
nv set vrf default router bgp neighbor swp60 type unnumbered
nv set vrf default router bgp neighbor swp61 peer-group underlay
nv set vrf default router bgp neighbor swp61 type unnumbered
nv set vrf default router bgp neighbor swp62 peer-group underlay
nv set vrf default router bgp neighbor swp62 type unnumbered
nv set vrf default router bgp neighbor swp63 peer-group underlay
nv set vrf default router bgp neighbor swp63 type unnumbered
nv set vrf default router bgp neighbor swp64 peer-group underlay
nv set vrf default router bgp neighbor swp64 type unnumbered
nv set vrf default router bgp peer-group underlay remote-as external
nv set vrf default router bgp router-id 10.10.10.1
nv set vrf mgmt router static 0.0.0.0/0 address-family ipv4-unicast
nv set vrf mgmt router static 0.0.0.0/0 via 192.168.200.1 type ipv4-address
```

