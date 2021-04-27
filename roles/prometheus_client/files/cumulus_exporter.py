#!/usr/bin/python3

from prometheus_client import start_http_server, Gauge, Enum, Counter
import os
import json
import time


#######################
#     CLAG Status     #
#######################

clag = {}

clag["clag-interfaces-state"] = Enum('clag_int_state', 'CLAG Interfaces State', \
    ['clag_interface', 'interface_clag_id', 'peer_interface', 'clag_interface_status'], states=['up','down'])
clag["clag-status"] = Enum('clag_status', 'CLAG Status', \
    ['backup_active', 'backup_ip', 'backup_reason', 'linklocal', 'our_id', 'our_priority', 'our_role', 'peer_alive', 'peer_id', 'peer_interface', 'peer_ip', 'peer_priority', 'peer_role', 'system_mac', 'vxlan_anycast_ip'], \
        states=['true','false'])

def getCLAGStatus():
    cmd = 'show clag json'
    clag_status = json.loads(os.popen("net " + cmd).read())

    for key in clag:
        clag[key]._metrics.clear()
    
#    if(!Object.keys(response.clag).length):
        for item in clag_status:
            if item == 'status':
                bool_peer_status = clag_status[item]['peerAlive']       #peer status as JSON boolean (True/False)
                str_peer_status = str(bool_peer_status)                 #convert peer status from JSON boolean to string
                str_peer_status = str_peer_status.lower()               #lowecase string to true/false
                clag["clag-status"].labels(backup_active=clag_status[item]['backupActive'], backup_ip=clag_status[item]['backupIp'], backup_reason=clag_status[item]['backupReason'], \
                    linklocal=clag_status[item]['linklocal'], our_id=clag_status[item]['ourId'], our_priority=clag_status[item]['ourPriority'], our_role=clag_status[item]['ourRole'], \
                        peer_alive=clag_status[item]['peerAlive'], peer_id=clag_status[item]['peerId'], peer_interface=clag_status[item]['peerIf'], peer_ip=clag_status[item]['peerIp'], \
                            peer_priority=clag_status[item]['peerPriority'], peer_role=clag_status[item]['peerRole'], system_mac=clag_status[item]['sysMac'], vxlan_anycast_ip=clag_status[item]['vxlanAnycast']). \
                                state(str_peer_status)
            elif item == 'clagIntfs':
                for interface in clag_status[item]:
                    if 'peerIf' in clag_status[item][interface]:
                        clag["clag-interfaces-state"].labels(clag_interface=interface, interface_clag_id=clag_status[item][interface]['clagId'], peer_interface=clag_status[item][interface]['peerIf'], \
                            clag_interface_status=clag_status[item][interface]['status']).state(clag_status[item][interface]['operstate'])
            else:
                continue

#######################
#   BGP Statistics    #
#######################

bgp = {}

bgp["bgp-peer-pfxRcd"] = Gauge('bgp_peer_pfxRcd', 'BGP Peer Prefixes Received', ['addr_family', 'peer_id', 'peer_hostname', 'peer_id_type', 'remote_as_num'])
bgp["bgp-peer-state"] = Enum('bgp_peer_state', 'BGP Peer State', ['addr_family', 'peer_id', 'peer_id_type', 'peer_hostname', 'remote_as_num'], states=['Established', 'Connect', 'Active', 'OpenSent', 'Idle', 'Idle (Admin)'])
bgp["bgp-peer-msgRcvd"] = Gauge('bgp_peer_msgRcvd', 'BGP Peer Messages Received', ['addr_family', 'peer_id', 'peer_id_type', 'peer_hostname', 'remote_as_num'])
bgp["bgp-peer-msgSent"] = Gauge('bgp_peer_msgSent', 'BGP Peer Messages Sent', ['addr_family', 'peer_id', 'peer_id_type', 'peer_hostname', 'remote_as_num'])
bgp["bgp-peer-peerUptime"] = Gauge('bgp_peer_peerUptime', 'BGP Peer Uptime', ['addr_family', 'peer_id', 'peer_id_type', 'peer_hostname', 'remote_as_num'])

def getBGP():
    cmd = 'show bgp summary json'
    bgpsum = json.loads(os.popen("net " + cmd).read())

    for key in bgp:
        bgp[key]._metrics.clear()

    for af in bgpsum:
        if 'peers' in bgpsum[af]:
            for peer in bgpsum[af]['peers']:
                if 'hostname' in peer:
                    bgp["bgp-peer-pfxRcd"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                        peer_hostname=bgpsum[af]['peers'][peer]['hostname'], remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(bgpsum[af]['peers'][peer]['pfxRcd'])
                    bgp["bgp-peer-state"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                        peer_hostname=bgpsum[af]['peers'][peer]['hostname'], remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).state(bgpsum[af]['peers'][peer]['state'])
                    bgp["bgp-peer-msgRcvd"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                        peer_hostname=bgpsum[af]['peers'][peer]['hostname'], remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(bgpsum[af]['peers'][peer]['msgRcvd'])
                    bgp["bgp-peer-msgSent"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                        peer_hostname=bgpsum[af]['peers'][peer]['hostname'], remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(bgpsum[af]['peers'][peer]['msgSent'])
                    bgp["bgp-peer-peerUptime"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                        peer_hostname=bgpsum[af]['peers'][peer]['hostname'], remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(int(bgpsum[af]['peers'][peer]['peerUptimeMsec'])/1000)
                else:
                        bgp["bgp-peer-pfxRcd"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                            peer_hostname=bgpsum[af]['peers'][peer].get('hostname', "None"), remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(bgpsum[af]['peers'][peer]['pfxRcd'])
                        bgp["bgp-peer-state"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                            peer_hostname=bgpsum[af]['peers'][peer].get('hostname', "None"), remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).state(bgpsum[af]['peers'][peer]['state'])
                        bgp["bgp-peer-msgRcvd"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                            peer_hostname=bgpsum[af]['peers'][peer].get('hostname', "None"), remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(bgpsum[af]['peers'][peer]['msgRcvd'])
                        bgp["bgp-peer-msgSent"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                            peer_hostname=bgpsum[af]['peers'][peer].get('hostname', "None"), remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(bgpsum[af]['peers'][peer]['msgSent'])
                        bgp["bgp-peer-peerUptime"].labels(addr_family=af, peer_id=peer, peer_id_type=bgpsum[af]['peers'][peer]['idType'], \
                            peer_hostname=bgpsum[af]['peers'][peer].get('hostname', "None"), remote_as_num=bgpsum[af]['peers'][peer]['remoteAs']).set(int(bgpsum[af]['peers'][peer]['peerUptimeMsec']) / 1000)
        else:
            continue

#######################
#   Routes Summary    #
#######################

routes = {}

routes["routes-summary-total"] = Gauge('routes_summary_total', 'Total Routes', ['routes_total'])
routes["routes-summary-total-fib"] = Gauge('routes_summary_total_fib', 'Total Routes in FIB', ['routes_total_fib'])

def getTotalRoutes():
    cmd = 'show ip route summary json'
    totalroutes = json.loads(os.popen("sudo vtysh -c \"" + cmd + "\"").read())

    for key in routes:
        routes[key]._metrics.clear()

    routes["routes-summary-total"].labels(routes_total=totalroutes['routesTotal']).set(totalroutes['routesTotal'])
    routes["routes-summary-total-fib"].labels(routes_total_fib=totalroutes['routesTotalFib']).set(totalroutes['routesTotalFib'])

#######################
# Interfaces Counters #
#######################

int_counters = {}

#int_counters["interfaces-counters-flg"] = Gauge('int_counters_flg', 'Interfces Flag', ['int'])
int_counters["interfaces-counters-mtu"] = Gauge('int_counters_mtu', 'Interfces MTU', ['interface'])
int_counters["interfaces-counters-rx-drp"] = Gauge('int_counters_rx_drp', 'Interfces RX DROP Counters', ['interface'])
int_counters["interfaces-counters-rx-err"] = Gauge('int_counters_rx_err', 'Interfces RX ERROR Counters', ['interface'])
int_counters["interfaces-counters-rx-ok"] = Gauge('int_counters_rx_ok', 'Interfces RX OK Counters', ['interface'])
int_counters["interfaces-counters-rx-ovr"] = Gauge('int_counters_rx_ovr', 'Interfces RX OVERSIZE Counters', ['interface'])
int_counters["interfaces-counters-tx-drp"] = Gauge('int_counters_tx_drp', 'Interfces TX DROP Counters', ['interface'])
int_counters["interfaces-counters-tx-err"] = Gauge('int_counters_tx_err', 'Interfces TX ERROR Counters', ['interface'])
int_counters["interfaces-counters-tx-ok"] = Gauge('int_counters_tx_ok', 'Interfces TX OK Counters', ['interface'])
int_counters["interfaces-counters-tx-ovr"] = Gauge('int_counters_tx_ovr', 'Interfces TX OVERSIZE Counters', ['interface'])

def getIntCntrs():
    cmd = 'show counters json'
    int_cntrs = json.loads(os.popen("net " + cmd).read())

    for interface in int_cntrs:
#        int_counters["interfaces-counters-flg"].labels(int=interface).set(int_cntrs[interface]['Flg'])
        int_counters["interfaces-counters-mtu"].labels(interface=interface).set(int_cntrs[interface]['MTU'])
        int_counters["interfaces-counters-rx-drp"].labels(interface=interface).set(int_cntrs[interface]['RX_DRP'])
        int_counters["interfaces-counters-rx-err"].labels(interface=interface).set(int_cntrs[interface]['RX_ERR'])
        int_counters["interfaces-counters-rx-ok"].labels(interface=interface).set(int_cntrs[interface]['RX_OK'])
        int_counters["interfaces-counters-rx-ovr"].labels(interface=interface).set(int_cntrs[interface]['RX_OVR'])
        int_counters["interfaces-counters-tx-drp"].labels(interface=interface).set(int_cntrs[interface]['TX_DRP'])
        int_counters["interfaces-counters-tx-err"].labels(interface=interface).set(int_cntrs[interface]['TX_ERR'])
        int_counters["interfaces-counters-tx-ok"].labels(interface=interface).set(int_cntrs[interface]['TX_OK'])
        int_counters["interfaces-counters-tx-ovr"].labels(interface=interface).set(int_cntrs[interface]['TX_OVR'])

if __name__ == '__main__':
    start_http_server(9557)
    while True:
        getIntCntrs()
        getBGP()
        getCLAGStatus()
        getTotalRoutes()
        time.sleep(5)
