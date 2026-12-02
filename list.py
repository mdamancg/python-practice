# Input: l1 = [2,4,3], l2 = [5,6,4]
# Output: [7,0,8]
# Explanation: 342 + 465 = 807.

# marks=[
#     [2,4,3],
#     [5,6,4],
# ]
# for i in range(len(marks[0])):
#     sum=0
#     for j in range(len(marks)):
#             sum += marks[j][i]
#     print(sum,end=" ")

# number=list(map(int,input("Enter your number here: ").split()))
# number1=int(input("Enter your number here:"))
# number.append(number1)
# print(number)

# fruits=["Apple","Mango"]
# fruits.insert(1,"banana")
# print(fruits)

# number=list(map(int,input("Enter your marks here: ").split()))
# number1=int(input("Enter your number you want to delete here: "))
# del number[number1]
# print(number)

# number=list(map(int,input("Enter your marks here: ").split()))
# number.clear()
# print(number)

# number=list(map(int,input("Enter your marks here: ").split()))
# number1=int(input("Enter your number you want to count: "))
# print(number.count(number1))

# number=list(map(int,input("Enter your marks here: ").split()))
# number.sort()
# print(number)
# number.reverse()
# print(number)

# number=[3,1,2]
# result=number.sort()
# print(number)
# print(result)

# fruits=list(map(str,input("Enter your fruits here: ").split()))
# print("banana" in fruits)
# print("grapes" in fruits)
# print("grapes" not in fruits)

# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         print(matrix[j][i], end=" ")
#     print()

# colors=["red","yellow","green"]
# colors[1]="blue"
# print(colors)

# numbers=[10,20,30,40]
# for number in numbers:
#     print(number)

# names=["MD","AMAN","ALI","KHAN"]
# for index in range(len(names)):
#     print(index,names[index])

# fruits=["Apple","mango"]
# fruits.insert(1,"banana")
# print(fruits)

# numbers=[10,20]
# numbers.extend([30,40])
# print(numbers)

# numbers=[10,20,30,40]
# numbers.remove(1)
# print(numbers)

# numbers=[10,20,30,40]
# del numbers[1]
# print(numbers)


# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         print(matrix[j][i], end=" ")
#     print()


# marks=[
#     [80,75,90],
#     [70,85,70],
#     [95,90,88]
# ]
# total=0
# for mark in marks[0]:
#     total+=mark
# print("Total marks:",total)

# import copy
# numbers=[30,20,[10,30],40]
# # del numbers[2]
# newList=numbers.copy()
# newList[1]=70
# newList[2][0]=50
# # del numbers[2]
# print(numbers)
# print(newList)

# first=(10,20)
# second=(30,40)
# result=first+second
# print(result)

# number=(1,2)
# result=number*3
# print(result)

# fruits=("apple","banana","mango")
# print("banana" in fruits)

# marks=(70,80,90,100)
# print(min(marks))
# print(max(marks))
# print(sum(marks))

# data=(10,[20,30],40)
# data[1].append(50)
# print(data)

numbers=(10,20,30,40,50)
first,middle,*last=numbers
print(first)
print(middle)
print(last)