# Prometheus Server and Client Inventory

This repository holds all the configurations for Prometheus server, Grafana server and targets installation. 

The fabric topology of is based on EVPN Symmetric Mode demo. For more information check out https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/igor_test/inventories/evpn_symmetric

## Prometheus Server Architecture

![Prometheus Server Architechture](images/architecture.png "Prometheus Server Architechture")

Prometheus is an open-source project for monitoring and alerting. Most of its componens are written in Go which makes it easier to build and deploy static binaries.
Between its components we can find the main Prometheus Server which is responsible to scrape and store time series data from the client libraries and special exporters. There are also components such as push-gateway for short-lived jobs and alert manager to handle the alerts set by the user. 
It is a multi-dimensional data model, where the time series data identified by metric name and key/value pairs. The date collection happes via a pull model over HTTP, or push model via intermediary gateways. The data query is done by using PromQL (Prometheus Query Language) query language, which allows us to select and aggregate time series data in real time. As Prometheus doesn't relay on distributed storage, all single servers are autonomous.

### Demo Architecture

The demo components will be installed on all fabric devices - `switches`, `borders`, `firewalls` and the `oob-mgmt-server`.

On the `oob-mgmt-server`:

* Proemtheus Server
* Grafana Server 

On the `leafs`, `spines`, `borders` and `fws`:

* Prometheus Node Exporter
* Cumulus Exporter

### Prometheus Features in this Demo

The demo includes the metric pulling from the exporters running on the `Prometheus Targets` and their visualization in the `Prometheus Web Ui` and `Grafana` server using PromQL.

At this stage, `Pushgatway` pulling method, targets discovery using `Service discovery`, and pushing alerts to the `Alertmanager` not included.

### Prometheus Server Configuration

Server runtime configuration:
* Prometheus server location on `oob-mgmt-server` - `/usr/local/bin/prometheus_server/`
* Metrics data location on `oob-mgmt-server` - `/usr/local/bin/prometheus_server/`
* Prometheus data storage retention time - 7 days

Prometheus server general configuration set in the `prometheus.yml` file. 
This file includes all the targets scraped by the server, scrape interval, etc.

* `prometheus.yml` location on `oob-mgmt-server` - `/usr/local/bin/prometheus_server/`
* Scrape Interval - 5 seconds
* Node exporter HTTP port - 9100
* Cumulus exporter HTTP port - 9557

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
ansible-playbook playbooks/deploy.yml -i inventories/prometheus_demo/hosts --diff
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

![Status Targets](images/status_targets.png "Status Targets")

Verify that the `prometheus`, `cumulus_exporter` and `node_exporter` are all `UP`: 

![Targets](images/targets_up.PNG "Targets")

Go to the `Graph` tab and query the metrics: 

![Metrics](images/metric_select.png "Metrics")

**Note: Metric names auto complition is avalible while typing it the query line in the GUI.** 

They are also avalibe from the command-line by performing `curl` on the target's exporter port. 

Example snippet of the avalible `cumulus_exporter` metrics in CLI:
```
cumulus@oob-mgmt-server:~$ sudo curl http://leaf01:9557

###
Many parts of the output omitted for better presentation
###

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

###
Many parts of the output omitted for better presentation
###
```

When selected, a table of all avalible metric data will be presented with their values

![Metric Values](images/metric_values.PNG "Metric Values")

Query for a specific metric values using the PromQL query language. 

e.g. BGP Established peers - `bgp_peer_state{bgp_peer_state="Established"}`

![BGP Established](images/bgp_peer_state_query.PNG "BGP Established")

BGP Established peers in EVPN address-family - `bgp_peer_state{bgp_peer_state="Established",addr_family="l2vpn evpn"}`

![BGP Established EVPN](images/bgp_peer_state_evpn_query.PNG "BGP Established EVPN")

For graphical presentation of the metrics queries, switch the `Table` view to the `Graph`:

![BGP Established EVPN](images/bgp_peer_state_evpn_query_graph.PNG "BGP Established EVPN")

For all avalible metrics included in the `node_exporter` checkout and `cumulus_exporter` check out the `Prometheus_client` role - https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/tree/igor_test/roles/prometheus_client

Open the Grafana Server GUI using the created service and login using user `admin` (default password is `admin`*)

*You can skip the default password change by pressing `Skip`

![Grafana Server GUI](images/grafana_server_gui.PNG "Grafana Server GUI")

Prometheus datasource is automatically imported into Grafana by ansible task. Verify it is imported by checking the `Data Sources` in the `Configuration` tab

![Grafana Prometheus Data Source](images/grafana_prom_data_source.png "Grafana Prometheus Data Source")

Node Exporter dashboard is also automatically imported into Grafana. Verify it is present and funcitonal by selecting* `Node Exporter Full` dashboard in the `Manage` section of the `Dashboards` tab. 

*After selecting the dashboard once, it will be avaliable in Grafana Home page (you can also add it to favorites).

![Grafana Node Exporter Dashboard Select](images/grafana_node_exporter_dashboard_select.png "Grafana Node Exporter Dashboard Select")

Examine the metrics of each device in the dashboard.

![Grafana Node Exporter Dashboard](images/grafana_node_exporter_dashboard.PNG "Grafana Node Exporter Dashboard")

**Note: Node Exporter metrics can be seen also using the Prometheus GUI, and the command-lind by performing `curl` on the target's exporter port.**

Example snippet of the avalible `node_exporter` metrics in CLI:
```
cumulus@oob-mgmt-server:~$ sudo curl http://leaf01:9100/metrics

###
Many parts of the output omitted for better presentation
###

# HELP node_arp_entries ARP entries by device
# TYPE node_arp_entries gauge
node_arp_entries{device="eth0"} 3
node_arp_entries{device="peerlink.4094"} 1
node_arp_entries{device="swp51"} 1
node_arp_entries{device="swp52"} 1
node_arp_entries{device="swp53"} 1
node_arp_entries{device="swp54"} 1
node_arp_entries{device="vlan10"} 1
node_arp_entries{device="vlan20"} 1
node_arp_entries{device="vlan30"} 1
# HELP node_bonding_active Number of active slaves per bonding interface.
# TYPE node_bonding_active gauge
node_bonding_active{master="bond1"} 1
node_bonding_active{master="bond2"} 1
node_bonding_active{master="bond3"} 1
node_bonding_active{master="peerlink"} 2
# HELP node_bonding_slaves Number of configured slaves per bonding interface.
# TYPE node_bonding_slaves gauge
node_bonding_slaves{master="bond1"} 1
node_bonding_slaves{master="bond2"} 1
node_bonding_slaves{master="bond3"} 1
node_bonding_slaves{master="peerlink"} 2
# HELP node_hwmon_fan_min_rpm Hardware monitor for fan revolutions per minute (min)
# TYPE node_hwmon_fan_min_rpm gauge
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan1"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan2"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan3"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan4"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan5"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan6"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan7"} 2500
node_hwmon_fan_min_rpm{chip="platform_cumulus_vx_cpld_0",sensor="fan8"} 2500

###
Many parts of the output omitted for better presentation
###
```
Example snippet of the avalible `node_exporter` metrics in Prometheus GUI:

![Node Exporter Prometheus GUI](images/node_exporter_prometheus_gui.png "Node Exporter Prometheus GUI")

To query a specific key/value pair/s from the data series, we use the PromQL. 

Examine of query in Proemtheus GUI:

![Query Proemtheus GUI](images/query_prometheus_gui.PNG "Query Proemtheus GUI")

Examine of query in Proemtheus GUI:

![Query Grafana GUI](images/query_grafana_gui.PNG "Query Grafana GUI")
<!-- AIR:tour -->
