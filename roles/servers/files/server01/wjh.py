#! /usr/bin/env python

import threading
from scapy.all import *

packets = [
    Ether()/IP(src="10.1.10.101", dst="10.1.20.104",ttl=1)/UDP(sport=20120,dport=12345),
    Ether(src="aa:bb:cc:01:12:34", dst="01:80:C2:00:00:01")/IP(src="10.1.10.101",dst="10.1.20.104")/TCP(sport=65221, dport=15553),
    Ether()/IP(src="225.10.10.10", dst="10.1.20.104")/UDP(sport=2020,dport=15645),
    Ether(src="04:3f:72:33:23:aa", dst="04:3f:72:db:22:a1")/Dot1Q(vlan=100)/IP(src="10.1.10.101",dst="10.1.10.103")/UDP(sport=22556, dport=12345),
    Ether(src="01:00:5e:12:b1:01", dst="04:3f:72:db:fc:0d")/IP(src="10.1.10.101",dst="10.1.20.104")/TCP(sport=1131, dport=22222),
    Ether()/IP(src="240.1.10.101", dst="10.1.20.104"),
    Ether()/IP(src="0.0.0.0", dst="10.1.20.102")/TCP(sport=1220,dport=80),
    Ether(src="aa:bb:cc:dd:ee:ff", dst="aa:bb:cc:dd:ee:ff")/IP(src="10.1.10.101",dst="10.1.20.104")/TCP(sport=23333, dport=3556),
    Ether()/IP(src="10.1.10.101", dst="169.254.0.0")/UDP(sport=8566, dport=5569),
    Ether()/IP(src="255.255.255.255", dst="10.1.20.102")/TCP(sport=1220,dport=80),
    Ether()/IP(src="10.1.10.101",dst="10.1.10.101")/TCP(sport=2222, dport=3333),
    Ether()/IP(src="10.1.10.101",dst="127.0.0.1")/TCP(sport=8566, dport=5569)
]

def send_packet(pkt):
    sendp(pkt, iface="uplink", loop=1, inter=0.5)

threads = []

for pkt in packets:
    t = threading.Thread(target=send_packet, args=(pkt,))
    threads.append(t)
    t.start()
