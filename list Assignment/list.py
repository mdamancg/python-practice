#                      list Assignment                                   list Assignment

# num=[1,2,3,4,5]
# print(num[0])
# print(num[1])

# num=[1,2,3,4,5]
# num[0]=8
#print(num)

#3
# number=[1,2,3,4,5]
# for numbers in number:
#     print(numbers)

#4

# number=[1,2,3,4]
# number.append(0)
# print(number)

# fruits=["apple","Mango"]
# fruits.insert(1,"Banana")
# print(fruits)

# number=[10,20]
# number.extend([30,40])
# print(number)

#5

# number=[1,2,3,4,5,6]
# number.remove(1)
# print(number)

# number=[1,2,3,4,5]
# number.pop()
# print(number)

#6

# name=list(map(str,input("Enter names here:").split()))
# print("MD" in name)

#7

# num=list(map(int,input("Enter your number: ").split()))
# print(len(num))

#8

# num=list(map(int,input("Enter number here: ").split()))
# print(num[0:6])

#9

# num=list(map(int,input("Enter number here: ").split()))
# print(num[::2])

#10

# num=list(map(int,input("Enter number here: ").split()))
# print(num[::-1])

#11

# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for number in matrix[1]:
#     print(number)

#12

# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         print(matrix[i][j],end=" ")
#     print()

#13
# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]
# total=0
# for mark in marks[0]:
#     total+=mark
# print(total)

#14

# a=[
#     [1,2],
#     [3,4]
# ]
# b=[
#     [5,6],
#     [7,8]
# ]
# result=[
#     [0,0],
#     [0,0]
# ]
# for row in range(2):
#     for column in range(2):
#         result[row][column]=a[row][column]+b[row][column]
# print(result)