#removing items
#pop method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",         
  "year": 1964
}
thisdict.pop("model")
print(thisdict)

#popitem() method
thisdict1 = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict1.popitem()    #it will remove last key and value from the dictionaries
print(thisdict1)

#del method
thisdict2 = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del thisdict2["model"]
print(thisdict2)

#thisdict = {
#  "brand": "Ford",
 # "model": "Mustang",
 # "year": 1964
#}
#del thisdict
#print(thisdict) #this will cause an error because "thisdict" no longer exists.

#clear method()
thisdict4 = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict4.clear()
print(thisdict4)