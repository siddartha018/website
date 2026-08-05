#!/usr/bin/env python

# Just prints standard out and sleeps for 10 seconds.
import sys
import time
import utils.transport
import utils.session
print("Processing " + sys.stdin.readlines()[0])
time.sleep(10)
