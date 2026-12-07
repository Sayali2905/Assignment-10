# Write a program to remove all occurrences of a given element in the list.
list1 = [1, 2, 3, 4, 5, 2, 6, 2, 7]
# element = int(input("Enter the element to remove: "))

# while element in list1:
#     list1.remove(element)

# print("List after removing all occurrences of", element, ":", list1)


ele = int(input("Enter the element to remove: "))

list2 = []

for i in list1:
    if i != ele:
        list2.append(i)

print(list1)        
print(list2)