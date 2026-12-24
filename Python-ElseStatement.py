#Else statement is like last and final conditions
#If if-statement and elif statement gets false then we use final condition as else-statement 

a = 200
b = 49
if b > a:
    print("b is greater than a")
elif b == a:
    print("b and a are equal")
else:
    print("a is greater than b")


#Else without elif
c = 198
d = 79
if d > c:
    print("b is greater than a")
else:
    print("b is not greater than a")      #else is a default action


#checking even or odd numbers
number = 7
if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")


#complete if-elif-else chain
temperature = 22
if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("It's warm outside!")
elif temperature > 10:
    print("It's cool outside!")
else:
    print("It's cold outside!")


#Else as a fallback(It is useful for handling error)
username = "Jenison"

if len(username) > 0:
    print(f"Welcome, {username}!")
else:
    print("Error: Username cannot be empty")