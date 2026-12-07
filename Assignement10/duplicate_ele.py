#Write a program to remove duplicates from the list.
list1 = [10, 20, 30, 20, 40, 10, 50]

list2 = []

for i in list1:
    if i not in list2:
        list2.append(i)
print(list1)
print("List after removing duplicates:", list2)