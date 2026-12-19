#packing a tuple
fruits1 = ("apple", "banana", "cherry")
print(fruits1)

#unpacking tuple
fruits2 = ("apple", "banana", "cherry")
(green, yellow, red) = fruits2
print(green)
print(yellow)
print(red)

#Using asterick *
fruits3 = ("apple", "banana", "cherry", "strawberry", "raspberry")
(white, blue, *black) = fruits3
print(white)
print(blue)
print(black)

fruits4 = ("apple", "mango", "papaya", "pineapple", "cherry")
(pale, *tropic, light) = fruits4
print(pale)
print(tropic)
print(light)
