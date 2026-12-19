thistuple = ("apple", "banana", "cherry")
print(thistuple)
print(type(thistuple))

#tuple without parentheses
thistuple1 = "apple", "banana", "cherry"
print(thistuple1)
print(type(thistuple1))

#tuple can have duplicate values because it is indexed
thistuple2 = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple2)

#tuple length
mytuple = ("apple", "banana", "cherry")
print(len(mytuple))

#create tuple with one item
tup1 = ("chess",)     #it is single item tuple and it also include comma at the last to be in class type = tuple
print(tup1)
print(type(tup1))

tup2 = ("chess")   #it is a single item string because it has no comma at the ending to be a tuple
print(tup2)
print(type(tup2))

#empty tuple
tups = ()
print(tups)
print(type(tups))

#tuple items can be of any data types
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)

print(tuple1)
print(tuple2)
print(tuple3)

#tuple can also contain items of different data types at once
tuple4 = ("abc", 34, True, 40, "male")
print(tuple4)

#tuple() constructer
tup4 = tuple(("banana", "apple", "cherry"))
print(tup4)
print(type(tup4))
