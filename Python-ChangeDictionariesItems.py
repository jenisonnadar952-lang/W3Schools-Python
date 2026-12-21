#change values
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["year"] = 2018
print(x)
print(thisdict)

#update dictionaries
#update method
thisdict1 = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict1.update({"year": 4040})
print(thisdict1)