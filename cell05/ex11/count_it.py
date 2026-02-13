#!/usr/bin/env python3
import sys
if len(sys.argv) < 2:
    print("none")
else:
    params = sys.argv[1:]
    print("parameters:", len(params))
    for p in params:
        print(p + ":", len(p))
