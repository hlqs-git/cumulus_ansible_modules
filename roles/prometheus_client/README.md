# Prometheus Client Role

## Node Exporter

The Prometheus Node Exporter exposes a wide variety of hardware- and kernel-related metrics.
For more information visit https://github.com/prometheus/node_exporter

## Cumulus Exporter

Cumulus custom Python based exporter which exposes CLAG, BGP and Interfaces Counters statistics from Cumulus Switches.

The exposed information contains:
- CLAG Status
- CLAG Interfaces States
- BGP Peers States 
- BGP Peers Statistics: 
    - Prefixes Recieved
    - Messages Sent
    - Messages Recieved
    - Peer Uptime
- Interfaeces Counters:
    - MTU
    - Rx Drops
    - RX Errors
    - Rx OK
    - Rx Oversize
    - Tx Drops
    - Tx Errors
    - Tx OK
    - Tx Oversize
