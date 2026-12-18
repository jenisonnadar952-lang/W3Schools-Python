#append items
thislist = ["apple", "banana", "cherry"]
thislist.append("grapes")
print(thislist)

#ex of insert()
thislist1 = ["apple", "banana", "cherry"]
thislist1.insert(1, "orange")              #insert is used to add items in a specific location whereas appen only adds at the end 
print(thislist1)

#extend list
mylist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
mylist.extend(tropical)
print(mylist)

#extend also add other data structers like tuple to the list
thislist2 = ["mango", "banana", "cherry"]
thistuple = ("kiwi", "jackfruit")
thislist2.extend(thistuple)
print(thislist2)
