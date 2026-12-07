# Write a program to find maximum and minimum element in a list.

li = [9,11,24, 5, 6, 7, 8, 48]
max = li[0]
min = li[0]

for i in li:
    if (max < i):
        max = i
    if (min > i):
        min = i

print("Maximum element in the list is:", max)
print("Minimum element in the list is:", min)
