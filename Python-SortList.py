#sort list alphanumerically
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

thislist1 = [100, 50, 65, 82, 23]
thislist1.sort()
print(thislist1)

#sort descending
mylist = ["orange", "mango", "kiwi", "pineapple", "banana"]
mylist.sort(reverse = True)
print(mylist)

mylist1 = [100, 50, 65, 82, 23]
mylist1.sort(reverse = True)
print(mylist1)

#case sensitive sort
my = ["banana", "Orange", "Kiwi", "cherry"]
my.sort()
print(my)

#case in-sensitive sort
my1 = ["banana", "Orange", "Kiwi", "cherry"]
my1.sort(key = str.lower)
print(my1)

#reverse()
shom = ["banana", "Orange", "Kiwi", "cherry"]
shom.reverse()                                     #it flips the whole list
print(shom)