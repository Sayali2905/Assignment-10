# Write a program of having n number of elements in the list and find out even
# and odd elements in that list and then create two separate lists which will have
# even elements and other will have odd elements.

n = int(input("Enter the number of elements in the list: "))
list = []

for i in range(n):
    element = int(input(f"Enter element {i + 1}: "))
    list.append(element)

even = []
odd = []

for i in list:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Original list:", list)
print("List with even elements:", even)
print("List with odd elements:", odd)