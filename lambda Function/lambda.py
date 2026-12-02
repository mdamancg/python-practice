#1

# add=lambda a,b:a+b
# a=int(input("Enter your number1 here: "))
# b=int(input("Enter your number2 here: "))
# print(add(a,b))

#2

# square=lambda number:number*number
# number=int(input("Enter your number here: "))
# print(square(number))

#3

# cube=lambda number:number**3
# number=int(input("Enter your number here: "))
# print(cube(number))

#4

# check=lambda n: "Even" if n%2==0 else "Odd"
# n=int(input("Enter your number here: "))
# print(check(n))

#5

# convert=lambda n:(n*9/5)+32
# n=int(input("Enter your number here: "))
# print(convert(n))

#6

# greater=lambda a,b: a if a>b else b
# a=int(input("Enter your number here: "))
# b=int(input("Enter your number2 here: "))
# print(greater(a,b))

#8

# n=lambda text:text.upper()
# text=input("Enter your text here: ")
# print(n(text))

#9

# last_char=lambda n:n[-1]
# n=input("Enter your character here: ")
# print(last_char(n))

#10
final_price=lambda price,discount:price-(price*discount/100)
print(final_price(1000,10))