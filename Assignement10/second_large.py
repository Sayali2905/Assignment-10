#Write a program to find the second largest element in the list.
list = [10,20,30,88,99]

largest = 0
second_largest = 0

for i in list:
    if (i > largest):
        second_largest = largest
        largest = i
    elif (i > second_largest and i != largest):
        second_largest = i

print("Second largest element in the list is:", second_largest)