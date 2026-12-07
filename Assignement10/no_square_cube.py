# Write a program to create three lists of numbers, their squares
# and cubes

n = int(input("Enter number of elements: "))

list1 = []
list2 = []
list3 = []

for i in range(n):
    num = int(input("Enter number: "))
    list1.append(num)

    square = num ** 2
    list2.append(square)

    cube = num ** 3
    list3.append(cube)

print("Numbers:", list1)
print("Squares:", list2)
print("Cubes:", list3)