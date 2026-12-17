#Ex is
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

#differenc between "is" and "=="
a = [1, 2]
b = [1, 2]

print(a == b)  # True: their contents are equal
print(a is b)  # False: they are separate lists

#Ex is not
x = ["apple", "banana"]
y = ["apple", "banana"]

print(x is not y)
