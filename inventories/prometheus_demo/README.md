# Prometheus Server and Client Inventory

This repository holds all the configurations for Prometheus server, Grafana server and targets installation. 
The demo components will be installed on all fabric devices: 

On the `oob-mgmt-server`:

* Proemtheus Server
* Grafana Server 

On the `leafs`, `spines`, `borders` and `fws`:

* Prometheus Node Exporter
* Cumulus Exporter

The fabric topology of is based on EVPN Symmetric Mode demo which uses the a standardized deployment using the following technologies:

* BGP underlay
* VXLAN encapsulation server connectivity
* EVPN symmetric mode control plane
* Distributed gateway routing, with SVI as gateways living on border leafs


## Demo architecture

### IPAM

Servers are configured for access vlan. The servers use a route for 10.0.0.0/8 pointing to the firewall (10.1.<VLAN#>.1).

```
server01 - vlan 10 - 10.1.10.101
server02 - vlan 20 - 10.1.20.102
server03 - vlan 30 - 10.1.30.103
server04 - vlan 10 - 10.1.10.104
server05 - vlan 20 - 10.1.20.105
server06 - vlan 30 - 10.1.30.106
leaf01   - vlan 10 - 10.1.10.1/10.1.10.2 - vrf RED
         - vlan 20 - 10.1.20.1/10.1.20.2 - vrf RED
         - vlan 30 - 10.1.30.1/10.1.30.2 - vrf BLUE
leaf02   - vlan 10 - 10.1.10.1/10.1.10.3 - vrf RED
         - vlan 20 - 10.1.20.1/10.1.20.3 - vrf RED
         - vlan 30 - 10.1.30.1/10.1.30.3 - vrf BLUE
leaf03   - vlan 10 - 10.1.10.1/10.1.10.4 - vrf RED
         - vlan 20 - 10.1.20.1/10.1.20.4 - vrf RED
         - vlan 30 - 10.1.30.1/10.1.30.4 - vrf BLUE
leaf04   - vlan 10 - 10.1.10.1/10.1.10.5 - vrf RED
         - vlan 20 - 10.1.20.1/10.1.20.5 - vrf RED
         - vlan 30 - 10.1.30.1/10.1.30.5 - vrf BLUE
border01 - vlan 10 - 10.1.10.1/10.1.10.2
         - vlan 20 - 10.1.20.1/10.1.20.2
border02 - vlan 10 - 10.1.10.1/10.1.10.3
         - vlan 20 - 10.1.20.1/10.1.20.3
```

### Features

This automation repo is used to demonstrate the following features:
 * BGP unnumbered underlay fabric
 * VXLAN overlay encapsulation data plane
 * EVPN overlay control plane

### PTM

```
cumulus@leaf01:mgmt-vrf:~$ sudo ptmctl -dl
------------------------------------------------------------------------------------------
port   cbl     exp            act            sysname   portID  portDescr    match   last
       status  nbr            nbr                                           on      upd
------------------------------------------------------------------------------------------
swp1   pass    server01:eth1  server01:eth1  server01  eth1    eth1         IfName   2s
swp2   pass    server02:eth1  server02:eth1  server02  eth1    eth1         IfName   2s
swp49  pass    leaf02:swp49   leaf02:swp49   leaf02    swp49   peerlink     IfName   2s
swp50  pass    leaf02:swp50   leaf02:swp50   leaf02    swp50   peerlink     IfName   2s
swp51  pass    spine01:swp1   spine01:swp1   spine01   swp1    fabric link  IfName   2s
swp52  pass    spine02:swp1   spine02:swp1   spine02   swp1    fabric link  IfName   2s
swp53  pass    spine03:swp1   spine03:swp1   spine03   swp1    fabric link  IfName   2s
swp54  pass    spine04:swp1   spine04:swp1   spine04   swp1    fabric link  IfName   2s
```

## Automation

### Ansible

Prerequisites:
- Cumulus Linux Reference Topology (cldemo2) has already been started and is running
- From a shell session on the oob-mgmt-server inside of the simulation

**Note: If you used the start-script.sh to start the simulation, the directory is already present on the oob-mgmt-server**

1) Clone the repo
```
git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git && cd cumulus_ansible_modules
```

2) Test ansible
```
ansible pod1 -i inventories/evpn_symmetric/hosts -m ping
```

3) Run the ansible playbook to deploy the demo to the fabric
```
ansible-playbook playbooks/deploy.yml -i inventories/evpn_symmetric/hosts --diff
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in `configs/`
<!-- AIR:tour -->
## Validate

### Prometheus Server 

Log into `oob-mgmt-server`:
```
Welcome to Ubuntu 18.04.5 LTS (GNU/Linux 4.15.0-140-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Thu May 13 08:29:02 UTC 2021

  System load:  0.17              Processes:           117
  Usage of /:   33.8% of 9.29GB   Users logged in:     1
  Memory usage: 45%               IP address for eth0: 169.254.0.2
  Swap usage:   0%                IP address for eth1: 192.168.200.1

 * Pure upstream Kubernetes 1.21, smallest, simplest cluster ops!

     https://microk8s.io/

41 packages can be updated.
25 of these updates are security updates.
To see these additional updates run: apt list --upgradable

New release '20.04.2 LTS' available.
Run 'do-release-upgrade' to upgrade to it.


Last login: Wed May 12 13:27:22 2021 from fd01:1:1:62ff::1
cumulus@oob-mgmt-server:~$
```

Check that Prometheus server proccess is running using the `ps -ef` command:
```
cumulus@oob-mgmt-server:~$ ps -ef | grep -i prometheus
root     14910     1  4 May12 ?        00:30:24 /usr/local/bin/prometheus_server/prometheus --config.file /usr/local/bin/prometheus_server/prometheus.yml --storage.tsdb.retention.time 7d --storage.tsdb.path /usr/local/bin/prometheus_server/
cumulus  25077 24710  0 08:32 pts/0    00:00:00 grep --color=auto -i prometheus
```

Verify that Prometheus server service is `active (running)` using the `sysmtectl` command:
```
cumulus@oob-mgmt-server:~$ sudo systemctl status prometheus_server
● prometheus_server.service - Prometheus server service
   Loaded: loaded (/etc/systemd/system/prometheus_server.service; enabled; vendor preset: enabled)
   Active: active (running) since Wed 2021-05-12 13:31:42 UTC; 19h ago
 Main PID: 14910 (prometheus)
    Tasks: 9 (limit: 1756)
   CGroup: /system.slice/prometheus_server.service
           └─14910 /usr/local/bin/prometheus_server/prometheus --config.file /usr/local/bin/prometheus_server/prometheus.yml --storage.tsdb.retention.time 7d --storage.tsdb.path /usr/local/bin/prometheus_server/

May 12 23:00:07 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-12T23:00:07.870Z caller=db.go:1230 component=tsdb msg="Deleting obsolete block" block=01F5GRAQ0A6SQARCPSYBXPBQYY
May 12 23:00:07 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-12T23:00:07.878Z caller=db.go:1230 component=tsdb msg="Deleting obsolete block" block=01F5GZ6EDTTNEFAX858AKCBW73
May 13 08:26:54 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:54.964Z caller=compact.go:507 component=tsdb msg="write block" mint=1620856800138 maxt=1620864000000 ulid=01F5JDBW6EA85F1B89W3J07
May 13 08:26:55 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:55.022Z caller=head.go:880 component=tsdb msg="Head GC completed" duration=53.266084ms
May 13 08:26:56 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:56.333Z caller=compact.go:507 component=tsdb msg="write block" mint=1620864000138 maxt=1620871200000 ulid=01F5JDBY6GZQPYBYVX9TN0H
May 13 08:26:56 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:56.388Z caller=head.go:880 component=tsdb msg="Head GC completed" duration=53.221701ms
May 13 08:26:56 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:56.496Z caller=compact.go:498 component=tsdb msg="write block resulted in empty block" mint=1620871200000 maxt=1620878400000 dura
May 13 08:26:56 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:56.518Z caller=head.go:880 component=tsdb msg="Head GC completed" duration=21.56149ms
May 13 08:26:56 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:26:56.519Z caller=checkpoint.go:95 component=tsdb msg="Creating checkpoint" from_segment=9 to_segment=10 mint=1620878400000
May 13 08:27:00 oob-mgmt-server prometheus[14910]: level=info ts=2021-05-13T08:27:00.234Z caller=head.go:977 component=tsdb msg="WAL checkpoint complete" first=9 last=10 duration=3.715532206s
```

Check that Grafana server proccess is running using the `ps -ef` command:
```
cumulus@oob-mgmt-server:~$ ps -ef | grep -i grafana
grafana  15108     1  0 May12 ?        00:00:44 /usr/sbin/grafana-server --config=/etc/grafana/grafana.ini --pidfile=/var/run/grafana/grafana-server.pid --packaging=deb cfg:default.paths.logs=/var/log/grafana cfg:default.paths.data=/var/lib/grafana cfg:default.paths.plugins=/var/lib/grafana/plugins cfg:default.paths.provisioning=/etc/grafana/provisioning
cumulus  25422 24710  0 08:35 pts/0    00:00:00 grep --color=auto -i grafana
```

Verify that Grafana server service is `active (running)` using the `sysmtectl` command:
```
cumulus@oob-mgmt-server:~$ sudo systemctl status grafana-server
● grafana-server.service - Grafana instance
   Loaded: loaded (/usr/lib/systemd/system/grafana-server.service; enabled; vendor preset: enabled)
   Active: active (running) since Wed 2021-05-12 13:31:48 UTC; 19h ago
     Docs: http://docs.grafana.org
 Main PID: 15108 (grafana-server)
    Tasks: 9 (limit: 1756)
   CGroup: /system.slice/grafana-server.service
           └─15108 /usr/sbin/grafana-server --config=/etc/grafana/grafana.ini --pidfile=/var/run/grafana/grafana-server.pid --packaging=deb cfg:default.paths.logs=/var/log/grafana cfg:default.paths.data=/var/lib

May 12 13:31:49 oob-mgmt-server grafana-server[15108]: {"@level":"debug","@message":"datasource: registering query type handler","@timestamp":"2021-05-12T13:31:49.222311Z","queryType":"server_error_500"}
May 12 13:31:49 oob-mgmt-server grafana-server[15108]: {"@level":"debug","@message":"datasource: registering query type handler","@timestamp":"2021-05-12T13:31:49.222338Z","queryType":"logs"}
May 12 13:31:49 oob-mgmt-server grafana-server[15108]: {"@level":"debug","@message":"datasource: registering query type handler","@timestamp":"2021-05-12T13:31:49.222364Z","queryType":"node_graph"}
May 12 13:31:49 oob-mgmt-server grafana-server[15108]: {"@level":"debug","@message":"datasource: registering query type fallback handler","@timestamp":"2021-05-12T13:31:49.222390Z"}
May 12 13:31:49 oob-mgmt-server grafana-server[15108]: t=2021-05-12T13:31:49+0000 lvl=info msg="HTTP Server Listen" logger=http.server address=[::]:3000 protocol=http subUrl= socket=
May 12 13:32:01 oob-mgmt-server grafana-server[15108]: t=2021-05-12T13:32:01+0000 lvl=info msg="Request Completed" logger=context userId=1 orgId=1 uname=admin method=POST path=/api/dashboards/db status=412 remot
May 12 13:32:15 oob-mgmt-server grafana-server[15108]: t=2021-05-12T13:32:15+0000 lvl=info msg="Request Completed" logger=context userId=0 orgId=0 uname= method=GET path=/ status=302 remote_addr=[fd01:1:1:62ff::
May 12 13:32:55 oob-mgmt-server grafana-server[15108]: t=2021-05-12T13:32:55+0000 lvl=info msg="Request Completed" logger=context userId=0 orgId=0 uname= method=POST path=/api/frontend-metrics status=401 remote_
May 12 13:38:59 oob-mgmt-server grafana-server[15108]: t=2021-05-12T13:38:59+0000 lvl=info msg="Successful Login" logger=http.server User=admin@localhost
May 12 13:41:49 oob-mgmt-server grafana-server[15108]: t=2021-05-12T13:41:49+0000 lvl=info msg="Database locked, sleeping then retrying" logger=sqlstore error="database is locked" retry=0
```

Create two HTTP type services on the `oob-mgmt-server:eth0` interfcae. On the demo dashboard, press the `ADD SERVICE` button:
* Prometheus Server - Service port `9090`
* Grafana Server - Service port `3000`

![Prometheus Server Service](images/prometheus_server_service.PNG "Prometheus Server Service")
![Grafana Server Service](images/grafana_server_service.PNG "Grafana Server Service")

Open the Prometheus Server GUI using the created service.

![Prometheus Server GUI](images/prometheus_server_gui.PNG "Prometheus Server GUI")

Go to the `Status` tab and choose `Targets`
![Status-Targets](images/status_targets.PNG "Status-Targets")

Verify that the `prometheus`, `cumulus_exporter` and `node_exporter` are all `UP`: 
![Targets](images/targets_up.PNG "Targets")

Go to the `Graph` tab and query the metrics: 
![Metrics](images/metric_select.PNG "Metrics")

Note: Metric names auto complition is avalible while typing the quesry line in the GUI. It is also avalibe from the command-line by performing `curl` on the target's exporter port. 
e.g. All avalible `cumulus_exporter` metrics:
```
cumulus@oob-mgmt-server:~$ sudo curl http://leaf01:9557
'''
Some of the output omitted for better presentation
'''
# TYPE clag_int_state gauge
clag_int_state{clag_int_state="up",clag_interface="bond1",clag_interface_status="dual",interface_clag_id="1",peer_interface="bond1"} 1.0
clag_int_state{clag_int_state="down",clag_interface="bond1",clag_interface_status="dual",interface_clag_id="1",peer_interface="bond1"} 0.0
clag_int_state{clag_int_state="up",clag_interface="bond2",clag_interface_status="dual",interface_clag_id="2",peer_interface="bond2"} 1.0
clag_int_state{clag_int_state="down",clag_interface="bond2",clag_interface_status="dual",interface_clag_id="2",peer_interface="bond2"} 0.0
clag_int_state{clag_int_state="up",clag_interface="bond3",clag_interface_status="dual",interface_clag_id="3",peer_interface="bond3"} 1.0
clag_int_state{clag_int_state="down",clag_interface="bond3",clag_interface_status="dual",interface_clag_id="3",peer_interface="bond3"} 0.0
clag_int_state{clag_int_state="up",clag_interface="vni10",clag_interface_status="dual",interface_clag_id="0",peer_interface="vni10"} 1.0
clag_int_state{clag_int_state="down",clag_interface="vni10",clag_interface_status="dual",interface_clag_id="0",peer_interface="vni10"} 0.0
clag_int_state{clag_int_state="up",clag_interface="vni20",clag_interface_status="dual",interface_clag_id="0",peer_interface="vni20"} 1.0
clag_int_state{clag_int_state="down",clag_interface="vni20",clag_interface_status="dual",interface_clag_id="0",peer_interface="vni20"} 0.0
clag_int_state{clag_int_state="up",clag_interface="vni30",clag_interface_status="dual",interface_clag_id="0",peer_interface="vni30"} 1.0
clag_int_state{clag_int_state="down",clag_interface="vni30",clag_interface_status="dual",interface_clag_id="0",peer_interface="vni30"} 0.0
clag_int_state{clag_int_state="up",clag_interface="vniBLUE",clag_interface_status="dual",interface_clag_id="0",peer_interface="vniBLUE"} 1.0
clag_int_state{clag_int_state="down",clag_interface="vniBLUE",clag_interface_status="dual",interface_clag_id="0",peer_interface="vniBLUE"} 0.0
clag_int_state{clag_int_state="up",clag_interface="vniRED",clag_interface_status="dual",interface_clag_id="0",peer_interface="vniRED"} 1.0
clag_int_state{clag_int_state="down",clag_interface="vniRED",clag_interface_status="dual",interface_clag_id="0",peer_interface="vniRED"} 0.0
# HELP clag_status CLAG Status
# TYPE clag_status gauge
clag_status{backup_active="True",backup_ip="10.10.10.2",backup_reason="",clag_status="true",linklocal="True",our_id="44:38:39:00:00:59",our_priority="1000",our_role="primary",peer_alive="True",peer_id="44:38:39:00:00:5a",peer_interface="peerlink.4094",peer_ip="fe80::4638:39ff:fe00:5a",peer_priority="32768",peer_role="secondary",system_mac="44:38:39:be:ef:aa",vxlan_anycast_ip="10.0.1.12"} 1.0
clag_status{backup_active="True",backup_ip="10.10.10.2",backup_reason="",clag_status="false",linklocal="True",our_id="44:38:39:00:00:59",our_priority="1000",our_role="primary",peer_alive="True",peer_id="44:38:39:00:00:5a",peer_interface="peerlink.4094",peer_ip="fe80::4638:39ff:fe00:5a",peer_priority="32768",peer_role="secondary",system_mac="44:38:39:be:ef:aa",vxlan_anycast_ip="10.0.1.12"} 0.0
# HELP bgp_peer_pfxRcd BGP Peer Prefixes Received
# TYPE bgp_peer_pfxRcd gauge
bgp_peer_pfxRcd{addr_family="ipv4 unicast",peer_hostname="leaf02",peer_id="peerlink.4094",peer_id_type="interface",remote_as_num="65102"} 12.0
bgp_peer_pfxRcd{addr_family="ipv4 unicast",peer_hostname="spine01",peer_id="swp51",peer_id_type="interface",remote_as_num="65100"} 8.0
bgp_peer_pfxRcd{addr_family="ipv4 unicast",peer_hostname="spine02",peer_id="swp52",peer_id_type="interface",remote_as_num="65100"} 9.0
bgp_peer_pfxRcd{addr_family="ipv4 unicast",peer_hostname="spine03",peer_id="swp53",peer_id_type="interface",remote_as_num="65100"} 9.0
bgp_peer_pfxRcd{addr_family="ipv4 unicast",peer_hostname="spine04",peer_id="swp54",peer_id_type="interface",remote_as_num="65100"} 8.0
bgp_peer_pfxRcd{addr_family="l2vpn evpn",peer_hostname="leaf02",peer_id="peerlink.4094",peer_id_type="interface",remote_as_num="65102"} 48.0
bgp_peer_pfxRcd{addr_family="l2vpn evpn",peer_hostname="spine01",peer_id="swp51",peer_id_type="interface",remote_as_num="65100"} 48.0
bgp_peer_pfxRcd{addr_family="l2vpn evpn",peer_hostname="spine02",peer_id="swp52",peer_id_type="interface",remote_as_num="65100"} 48.0
bgp_peer_pfxRcd{addr_family="l2vpn evpn",peer_hostname="spine03",peer_id="swp53",peer_id_type="interface",remote_as_num="65100"} 48.0
bgp_peer_pfxRcd{addr_family="l2vpn evpn",peer_hostname="spine04",peer_id="swp54",peer_id_type="interface",remote_as_num="65100"} 48.0
...
Some of the output omitted for better presentation
...
```






When selected, a table of all avalible metric data will be presented with their values
![Metric Values](images/metric_values.PNG "Metric Values")

Query for a specific metric values using the PromQL query language. 
e.g. 
BGP Establushed peers - `bgp_peer_state{bgp_peer_state="Established"}`
![BGP Established](images/bgp_peer_state_query.PNG "BGP Established")
BGP Establushed peers in EVPN address-family - `bgp_peer_state{bgp_peer_state="Established",addr_family="l2vpn evpn"}`
![BGP Established EVPN](images/bgp_peer_state_evpn_query.PNG "BGP Established EVPN")

For graphical presentation of the metrics queries, switch the `Table` to the `Graph` tab
![BGP Established EVPN](images/bgp_peer_state_evpn_query_graph.PNG "BGP Established EVPN")








Verify MAC entries are being learned on bridge of leaf01/leaf02:
```
cumulus@leaf01:mgmt-vrf:~$ net show bridge macs dynamic

VLAN      Master  Interface  MAC                TunnelDest  State   Flags          LastSeen
--------  ------  ---------  -----------------  ----------  ------  -------------  --------
10        bridge  peerlink   00:60:08:69:97:ef                                     00:00:23
10        bridge  peerlink   56:01:03:11:47:22              static                 00:05:04
10        bridge  peerlink   c2:18:4f:c6:b7:58                                     00:00:37
10        bridge  vni30010   0c:69:e0:a2:b1:9d              static                 00:05:01
10        bridge  vni30010   4e:98:e0:81:97:d5              static                 00:05:01
10        bridge  vni30010   7a:e6:4b:f5:63:c3                      offload        00:04:35
10        bridge  vni30010   9e:41:ad:5e:f5:4b              static                 00:05:01
10        bridge  vni30010   44:12:c5:47:81:78              static                 00:05:01
10        bridge  vni30010   e6:1f:a3:8a:ee:59                      offload        00:05:01
20        bridge  bond2      24:b9:ce:e5:de:f0                                     00:02:06
20        bridge  bond2      26:b9:ce:e5:de:f0                                     00:00:25
20        bridge  peerlink   6a:08:e9:37:a4:4c                                     00:00:37
20        bridge  peerlink   56:01:03:11:47:22              static                 00:05:04
20        bridge  vni30020   00:60:08:69:97:ef                      offload        00:05:01
20        bridge  vni30020   0c:69:e0:a2:b1:9d              static                 00:05:01
20        bridge  vni30020   4e:98:e0:81:97:d5              static                 00:05:01
20        bridge  vni30020   9e:41:ad:5e:f5:4b              static                 00:05:01
20        bridge  vni30020   14:18:d3:43:ea:7f                      offload        00:05:01
20        bridge  vni30020   16:18:d3:43:ea:7f                      offload        00:05:01
20        bridge  vni30020   44:12:c5:47:81:78              static                 00:05:01
30        bridge  bond3      00:60:08:69:97:ef                                     00:00:25
30        bridge  peerlink   56:01:03:11:47:22              static                 00:05:04
30        bridge  peerlink   ea:63:fb:86:a8:d3                                     00:00:37
30        bridge  vni30030   4e:98:e0:81:97:d5              static                 00:05:01
30        bridge  vni30030   8a:1a:c0:10:68:94                      offload        00:05:01
30        bridge  vni30030   9e:41:ad:5e:f5:4b              static                 00:05:01
30        bridge  vni30030   f0:bb:f8:c9:f9:70                      offload        00:05:01
30        bridge  vni30030   f2:bb:f8:c9:f9:70                      offload        00:05:01
4001      bridge  L3VNI_RED  4e:98:e0:81:97:d5                      offload        00:04:30
4001      bridge  L3VNI_RED  9e:41:ad:5e:f5:4b                      offload        00:05:01
4001      bridge  peerlink   56:01:03:11:47:22              static                 00:05:04
4002      bridge  peerlink   56:01:03:11:47:22              static                 00:05:04
untagged          L3VNI_RED  4e:98:e0:81:97:d5  10.0.1.2            self, offload  00:04:30
untagged          L3VNI_RED  9e:41:ad:5e:f5:4b  10.0.1.2            self, offload  00:05:01
untagged          vni30010   0c:69:e0:a2:b1:9d  10.0.1.254  static  self           00:05:01
untagged          vni30010   4e:98:e0:81:97:d5  10.0.1.2    static  self           00:05:01
untagged          vni30010   7a:e6:4b:f5:63:c3  10.0.1.2            self, offload  00:04:35
untagged          vni30010   9e:41:ad:5e:f5:4b  10.0.1.2    static  self           00:05:01
untagged          vni30010   44:12:c5:47:81:78  10.0.1.254  static  self           00:05:01
untagged          vni30010   e6:1f:a3:8a:ee:59  10.0.1.2            self, offload  00:05:01
untagged          vni30020   00:60:08:69:97:ef  10.0.1.2            self, offload  00:05:01
untagged          vni30020   0c:69:e0:a2:b1:9d  10.0.1.254  static  self           00:05:01
untagged          vni30020   4e:98:e0:81:97:d5  10.0.1.2    static  self           00:05:01
untagged          vni30020   9e:41:ad:5e:f5:4b  10.0.1.2    static  self           00:05:01
untagged          vni30020   14:18:d3:43:ea:7f  10.0.1.2            self, offload  00:05:01
untagged          vni30020   16:18:d3:43:ea:7f  10.0.1.2            self, offload  00:05:01
untagged          vni30020   44:12:c5:47:81:78  10.0.1.254  static  self           00:05:01
untagged          vni30030   4e:98:e0:81:97:d5  10.0.1.2    static  self           00:05:01
untagged          vni30030   8a:1a:c0:10:68:94  10.0.1.2            self, offload  00:05:01
untagged          vni30030   9e:41:ad:5e:f5:4b  10.0.1.2    static  self           00:05:01
untagged          vni30030   f0:bb:f8:c9:f9:70  10.0.1.2            self, offload  00:05:01
untagged          vni30030   f2:bb:f8:c9:f9:70  10.0.1.2            self, offload  00:05:01
```

Verify neighbor entries are being learned on leaf01/leaf02:
```
cumulus@leaf01:mgmt-vrf:~$ ip neighbor show
10.1.10.101 dev vlan10 lladdr c2:18:4f:c6:b7:58 REACHABLE
169.254.0.1 dev swp52 lladdr 6e:4b:8a:4a:70:07 PERMANENT
10.1.20.102 dev vlan20 lladdr 24:b9:ce:e5:de:f0 REACHABLE
10.1.10.101 dev vlan10-v0 lladdr c2:18:4f:c6:b7:58 STALE
10.1.20.3 dev vlan20 lladdr 56:01:03:11:47:22 PERMANENT
10.1.10.104 dev vlan10 lladdr 7a:e6:4b:f5:63:c3 offload NOARP
10.0.1.2 dev vlan4001 lladdr 9e:41:ad:5e:f5:4b offload NOARP
10.1.20.105 dev vlan20 lladdr 14:18:d3:43:ea:7f offload NOARP
169.254.0.1 dev peerlink.4094 lladdr 56:01:03:11:47:22 PERMANENT
10.1.20.102 dev vlan20-v0 lladdr 24:b9:ce:e5:de:f0 STALE
10.1.30.3 dev vlan30 lladdr 56:01:03:11:47:22 PERMANENT
10.1.10.3 dev vlan10 lladdr 56:01:03:11:47:22 PERMANENT
169.254.0.1 dev swp53 lladdr 36:8e:7e:3b:50:da PERMANENT
192.168.200.1 dev eth0 lladdr 8c:2d:5d:3e:18:d7 REACHABLE
169.254.0.1 dev swp51 lladdr 08:39:f8:e1:75:6d PERMANENT
169.254.0.1 dev swp54 lladdr 44:86:d1:fa:df:24 PERMANENT
```

Verify routes are learned over L3VNI for inter-VLAN routed peers:
```
cumulus@leaf01:mgmt-vrf:~$ net show route vrf RED
show ip route vrf RED
======================
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP,
       F - PBR,
       > - selected route, * - FIB route


VRF RED:
K * 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 00:06:16
C * 10.1.10.0/24 is directly connected, vlan10-v0, 00:06:08
C>* 10.1.10.0/24 is directly connected, vlan10, 00:06:08
B>* 10.1.10.104/32 [20/0] via 10.0.1.2, vlan4001 onlink, 00:05:35
C * 10.1.20.0/24 is directly connected, vlan20-v0, 00:06:08
C>* 10.1.20.0/24 is directly connected, vlan20, 00:06:08
B>* 10.1.20.105/32 [20/0] via 10.0.1.2, vlan4001 onlink, 00:06:07
```

Verify that MAC address of gateway is being populated into EVPN:
```
cumulus@leaf01:mgmt-vrf:~$ net show bgp l2vpn evpn route
BGP table version is 7, local router ID is 10.10.10.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
EVPN type-2 prefix: [2]:[ESI]:[EthTag]:[MAClen]:[MAC]:[IPlen]:[IP]
EVPN type-3 prefix: [3]:[EthTag]:[IPlen]:[OrigIP]
EVPN type-5 prefix: [5]:[ESI]:[EthTag]:[IPlen]:[IP]

   Network          Next Hop            Metric LocPrf Weight Path
                    Extended Community
...
Route Distinguisher: 10.10.10.4:4
...
*  [2]:[0]:[0]:[48]:[14:18:d3:43:ea:7f]:[32]:[10.1.20.105]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30020 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
*  [2]:[0]:[0]:[48]:[14:18:d3:43:ea:7f]:[32]:[10.1.20.105]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30020 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
*  [2]:[0]:[0]:[48]:[14:18:d3:43:ea:7f]:[32]:[10.1.20.105]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30020 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
*> [2]:[0]:[0]:[48]:[14:18:d3:43:ea:7f]:[32]:[10.1.20.105]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30020 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
...
Route Distinguisher: 10.10.10.4:6
...
*  [2]:[0]:[0]:[48]:[7a:e6:4b:f5:63:c3]:[32]:[10.1.10.104]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30010 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
*  [2]:[0]:[0]:[48]:[7a:e6:4b:f5:63:c3]:[32]:[10.1.10.104]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30010 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
*  [2]:[0]:[0]:[48]:[7a:e6:4b:f5:63:c3]:[32]:[10.1.10.104]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30010 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
*> [2]:[0]:[0]:[48]:[7a:e6:4b:f5:63:c3]:[32]:[10.1.10.104]
                    10.0.1.2                               0 65199 65102 i
                    RT:65102:30010 RT:65102:3004001 ET:8 Rmac:4e:98:e0:81:97:d5
```
<!-- AIR:tour -->
