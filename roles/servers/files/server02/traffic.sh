#!/bin/bash
# UDP traffic to server04 on port 22244

iperf -uc 10.1.10.104 -P24 -p 22244 -t 100000000

