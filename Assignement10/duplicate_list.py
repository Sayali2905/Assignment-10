# Write a program to create a duplicate of an existing list. It should not point to
# same list.
list1 = [1, 2, 3, 4, 5]
list2 = []

for i in list1:
    list2.append(i)

print("Original list:", list1)
print("Duplicate list:", list2)