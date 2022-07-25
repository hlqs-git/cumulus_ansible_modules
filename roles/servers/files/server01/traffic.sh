#!/bin/bash
# TCP traffic to server05 on port 44001

iperf -c 10.1.20.105 -P24 -p 44001 -t 100000000 &

