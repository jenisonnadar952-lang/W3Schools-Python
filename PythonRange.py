#Creating ranges
#range(start, stop, step)
a = range(10)  #ten is stop value

#Call range() With Two Arguments
b = range(3, 10)  # three is start and ten is stop

#Call range() With Three Arguments 
c = range(3, 10, 2)

#Using ranges
for i in range(10):
    print(i)

for j in range(2, 10):
    print(j)

for k in range(2, 20, 2):
    print(k)


#Using List to Display Ranges
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(5, 20, 3)))

#Slicing Ranges
r = range(10)
print(r[2])
print(r[:6])

#Membership Testing
f = range(0, 10, 2)
print(6 in r)
print(7 in r)

#length
l = range(0, 10, 2)
print(len(l))

