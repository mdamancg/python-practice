#                                 Recursion Assignment

#                                          1

# def print_message(message,n):
#     if n==0:
#         return
#     print(message)
#     print_message(message,n-1)
# print_message("Hello",3)

#2


# def print_even(n):
#     if n<2:
#         return
#     print_even(n-2)
#     print(n,end=" ")
# print_even(10)

#3
# add=0
# def print_odd(n):
#     global add
#     if n<1:
#         return
#     print_odd(n-2)
#     add += n
# print_odd(7)
# print(add)

#4

# def count_digit(number,target):
#     if number==0:
#         return 0
#     if number%10==target:
#         return 1+count_digit(number//10,target)
#     return count_digit(number//10,target)
# number=int(input("Enter your number here: "))
# target=int(input("Enter your target here: "))
# print(count_digit(number,target))

#5

# def count_product(n):
#     if n==0:
#         return 1
#     return (n%10)*count_product(n//10)
# n=int(input("Enter your number here: "))
# print(count_product(n))

#6

# def first_digit(n):
#     if n<10:
#         return n
#     return first_digit(n//10)
# n=int(input("Enter your number here to find first digit:"))
# print(first_digit(n))

#7

# def number_contain(number,target):
#     if number==0:
#         return False
#     if number%10==target:
#         return True
#     return number_contain(number//10,target)
# number=int(input("Enter your number here: "))
# target=int(input("Enter your target here: "))
# print(number_contain(number,target))

#8

# def count_char(n):
#     if n == "":
#         return 0
#     return 1 + count_char(n[1:])
# n=input("Enter your character here: ").lower()
# print(count_char(n))

#9








#10
def palindrome(n):
    if len(n)<=1:
        return True
    if n[0]!=n[-1]:
        return False
    return palindrome(n[1:-1])
print(palindrome("level"))