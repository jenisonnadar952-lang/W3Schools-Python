fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)

#looping through a string
for y in "banana":
    print(y)

#the break statement
fruits1 = ["blueberry", "orange", "kiwi"]
for a in fruits1:                               #Exit the loop when x is "banana":
    print(a)
    if a == "orange":
        break

fruits2 = ["blueberry", "orange", "kiwi"]
for b in fruits2:                               #Exit the loop when x is "banana", but this time the break comes before the print:
    if b == "orange":
        break
    print(b)

#the continue statement
fruits3 = ["apple", "banana", "cherry"]
for z in fruits3:
    if z == "banana":                    #banana is skipped
        continue
    print(z)

#the range() function
for l in range(6):
    print(l)

for u in range(2, 6):
    print(u)

for q in range(2, 30, 3):
    print(q)

#else in for loop
for f in range(6):
    print(f)
else:
    print("finally finished")

for o in range(6):
    if o == 3:
        break
    print(o)
else:
    print("over")

#nested loop
adj = ["red", "big", "tasty"]
fruits5 = ["apple", "banana", "cherry"]

for m in adj:
    for n in fruits5:
        print(m,n)

#the pass statement
for e in [0, 1, 2]:
    pass
 
