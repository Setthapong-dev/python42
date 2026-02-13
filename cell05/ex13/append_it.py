#!/usr/bin/env python3
import sys
if len(sys.argv) < 2:
    print("none")
else:
    for p in sys.argv[1:]:
        if not p.endswith("ism"):
            print(p + "ism")
