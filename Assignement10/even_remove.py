# Write a program to print list after removing even numbers.


list1 = [10, 15, 20, 25, 30, 35, 40]
list2 = []

for i in list1:
    if i % 2 != 0:
        list2.append(i)

print(list1)
print(list2)