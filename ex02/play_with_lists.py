#!/usr/bin/env python3

lis = [2, 8, 9, 48, 8, 22, -12, 2]
lis2 = []

for i in range(len(lis)):
    if lis[i]>=5 :
        lis2.append(lis[i] + 2)

print("Original list:", lis)
print("New list:", lis2)