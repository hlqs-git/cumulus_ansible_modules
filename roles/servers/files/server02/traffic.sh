#!/bin/bash
# UDP traffic to server03 on port 22255

iperf -uc 10.1.10.103 -P8 -p 22255 -t 100000000

