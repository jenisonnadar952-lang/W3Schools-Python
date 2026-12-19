#tuples are unchangeable but we can change value by converting a tuple into a list and then back to a tuple
x = ("apple", "banana", "cherry")
y = list(x)
y[0] = "kiwi"
x = tuple(y)
print(x)

#adding items by using same tricks
thistuple = ("apple", "banana", "cherry")
z = list(thistuple)
z.append("grapes")
thistuple = tuple(z)
print(thistuple)

#2nd ex
mytuple = ("apple", "banana", "cherry")
a = ("orange",)
mytuple += a
print(mytuple)

#remove items
m = ("apple", "banana", "cherry")
n = list(m)
n.remove("banana")
m = tuple(n)
print(m)
