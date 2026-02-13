#!/usr/bin/env python3
original = [2, 8, 9, 48, 8, 22, -12, 2]
new = [x + 2 for x in original if x > 5]
seen = set()
unique = []
for x in new:
    if x not in seen:
        seen.add(x)
        unique.append(x)
print(original)
print("{" + ", ".join(str(x) for x in unique) + "}")
