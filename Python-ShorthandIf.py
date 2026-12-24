#If you have only one statement to execute, you can put it on the same line as the if statement.
a = 5
b = 3
if a > b: print("a is greater than b")

#shorthand If...Else
c = 8
d = 78
print("c is greater than d") if c > d else print("c is not greater than d")

#Assign a Value With If ... Else
e = 10
f = 20
bigger = a if a > b else b
print("Bigger is:", bigger)

g = 330
f = 330
print("g is greater than f") if g > f else print("g and f are equal") if a == b else print("N")

#practical example
x = 15
y = 20
max_value = x if x > y else y
print("Maximum value", max_value)

username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)