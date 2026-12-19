#remove items

#remove () method
thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")                          #Note: If the item to remove does not exist, remove() will raise an error.
print(thisset)

#discard () method
thisset1 = {"apple", "banana", "cherry"}
thisset1.discard("apple")                         #Note: If the item to remove does not exist, discard() will NOT raise an error.
print(thisset1)

#pop () method
myset = {"chess", "ludo", "sudoko"}
myset.pop()                          #As set has no index that's why the pop will remove random items
print(myset)

thisset2 = {"apple", "banana", "cherry"}

x = thisset.pop()

print(x) #removed item

print(thisset2) #the set after removal

#Clear () method
games = {"GTA6", "God Of War", "RDR2"}
games.clear()                          #it will clear the items and leaves a empty set
print(games)

#del method
#games1 = {"GTA6", "God Of War", "RDR2"}
#del games1
#print(games1)                   #it will cause error because set it is completely deleted
