#!/usr/bin/env python3

lis = [2, 8, 9, 48, 8, 22, -12, 2]
set2 = set()

for i in range(len(lis)):
    if lis[i]>5 :
        set2.add(lis[i] + 2)

print("Original list:", lis)
print("New set:", set2)