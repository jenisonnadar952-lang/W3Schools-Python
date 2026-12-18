#remove a specified items
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)

#removes the first occurence of banana
thislist1 = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist1.remove("banana")
print(thislist1)

#removes a specified index
mylist = ["apple", "banana", "cherry"]
mylist.pop(2)                             #pop method removes a specified index
print(mylist)

boardgames = ["sudoko", "chess", "ludo"]
boardgames.pop()                         #if we don't specify the pop will remove the last index
print(boardgames)

#del keyword
foollist = ["apple", "banana", "cherry"]
del foollist[0]                              #deletes the item which is specified by the index
print(foollist)

#del can delete whole list
folist = ["apple", "banana", "cherry"]
del folist
#print(folist)    error due to whole list is deleted


#clear method
mach = ["PC", "laptop", "mobile"]
mach.clear()
print(mach)