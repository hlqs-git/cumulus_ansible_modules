# Grafana Server Role

Grafana Server role installs Grafana-server on the 'oob-mgmt-server', and adds Prometheus datasource by default. In addition, Node Exporter dashboard imported automatically to have all HW/OS information which exposed by the node exporter and scraped by the Prometheus server.

Note: There is no pre-built Cumulus Exporter dashboard. To present information exposed by the cumulus exporter, you can cutomize your own dashboard.
