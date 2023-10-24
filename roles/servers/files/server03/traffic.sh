#!/bin/bash
# TCP traffic to server06 on port 33366

iperf -c 10.1.30.106 -P16 -p 33366 -t 100000000

