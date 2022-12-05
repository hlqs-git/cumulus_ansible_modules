#!/bin/bash
# TCP traffic to server04 on port 11155

iperf -c 10.1.20.104 -P8 -p 11155 -t 100000000 

