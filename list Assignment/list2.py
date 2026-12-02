# num=list(map(int,input("Enter your number here: ").split()))
# print(num[0])
# print(num[1])

#2

# color=list(map(str,input("Enter color name: ").split()))
# num=int(input("Enter index number: "))
# print(color[num])


#3

# color=list(map(str,input("Enter color name: ").split()))
# num=int(input("Enter index number: "))
# print(color[num])

#4

# num=list(map(int,input("Enter your number list: ").split()))
# num[1]=85
# print(num)
# print(len(num))

#5

# numbers=list(map(int,input("Enter your number list: ").split()))
# num=int(input("Enter your number here:"))
# print(len(numbers))
# print(numbers[:num])

#6

# text=list(map(str,input("Enter your number list: ").split()))
# num=int(input("Enter your number here:"))
# print(len(text))
# print(text[2:num])

#7
# numbers=list(map(int,input("Enter your number list: ").split()))
# num=int(input("Enter your number here:"))
# print(len(numbers))
# print(numbers[:num:2])

#8

# numbers=list(map(int,input("Enter your number list: ").split()))
# num=int(input("Enter your number here:"))
# print(len(numbers))
# print(numbers[::-1])

#9
# numbers=list(map(int,input("Enter your number list: ").split()))
# num=int(input("Enter your number you want to append: "))
# numbers.append(num)
# print(len(numbers))
# print(numbers)

#10

# l1=[1,2,3]
# l1.extend([4,5,6])
# print(l1)

#11

# numbers=list(map(int,input("Enter your number list: ").split()))
# num=int(input("Enter your number your want to count: "))
# print(len(numbers))
# print(numbers.count(num))

#12

# numbers=list(map(int,input("Enter your number list: ").split()))
# numbers.sort()
# print(numbers)

#13

# matrix=[
#     [1,2,3],
#     [11,12,13],
#     [21,22,23]
# ]
# print(matrix[2][0])

#14
# marks = [
#     [1, 2, 3],
#     [65, 85, 70],
#     [4, 5, 6]
# ]
# total = 0
# for mark in marks[2]:
#     total += mark
# print(total)

#15

matrix1=[
    [1,2],
    [3,4]
]
matrix2=[
    [5,6],
    [7,8]
]
result=[
    [0,0],
    [0,0]
]
for row in range(2):
    for column in range(2):
        result[row][column]=matrix1[row][column]+matrix2[row][column]
print(result)