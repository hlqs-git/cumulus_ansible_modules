#!/bin/bash
# TCP traffic to server05 on port 11155

iperf -c 10.1.20.105 -P24 -p 11155 -t 100000000 &

