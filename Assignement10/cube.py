# Write a program to create a new list from existing list which contains cube of
# each number of list.

list1 = [1, 2, 3, 4, 5]
list2 = []

for i in list1:
    cube = i ** 3
    list2.append(cube)

print("Original list:", list1)
print("List with cubes:", list2)