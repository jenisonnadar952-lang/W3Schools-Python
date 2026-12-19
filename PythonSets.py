thisset = {"apple", "banana", "cherry"}
print(thisset)
print(type(thisset))

#duplicates not allowed
thisset1 = {"apple", "banana", "cherry", "apple"}
print(thisset1)

#True and 1 is considered as same value
thisset2 = {"apple", "banana", "cherry", True, 1, 2}
print(thisset2)

#False and 0 is considered as same value
thisset3 = {"apple", "banana", "cherry", False, 0, 2}
print(thisset3)

#length of the set
thisset4 = {"apple", "banana", "cherry"}
print(len(thisset4))

#set can be of any data types
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}

print(set1)
print(set2)
print(set3)

#set can also have multiple data types at once
set4 = {"abc", 34, True, 40, "male"}
print(set4)

#set constructor
set5 = set(("chess", "ludo", "sudoko"))
print(set5)
