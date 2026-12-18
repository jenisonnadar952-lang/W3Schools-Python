#change item value
thislist = ["apple", "banana", "cherry"]
thislist[1] = "grapes"
print(thislist)

#change a range of item value
mylist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
mylist[2:5] = ["grapes", "watermelon", "muskmelon"]
print(mylist)

#ex
folis = ["apple", "banana", "cherry"]
folis[1:2] = ["blackcurrant", "watermelon"]  #we can also replace one value by two value
print(folis)

#ex
folis1 = ["apple", "banana", "cherry"]
folis1[1:3] = ["watermelon"]                  #we can also replace two value by one value
print(folis1)

#insert items
fruits = ["apple", "banana", "cherry"]
fruits.insert(2, "watermelon")
print(fruits)
