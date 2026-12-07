#Write a program to reverse the list.
li = [1,2,3,4,5,6]

# using slicing
rev = li[::-1]
print(li)
print(rev)

# with using second list
l2 = []

for i in range(len(li)-1,-1,-1):
    l2.append(li[i])

print(li)
print(l2)


# without using second list

i = 0
j = 5

while i < j:
    temp = li[i]
    li[i] = li[j]
    li[j] = temp

    i = i + 1
    j = j - 1

print(li)