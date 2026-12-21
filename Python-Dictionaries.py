thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)
print(thisdict["brand"])

#duplicates not allowed
thisdict1 = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict1)
print(len(thisdict))  #length of dictionaries

#dictionaries can be of any types
mydict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}
print(mydict)
print(type(mydict))     #type of dictionaries

#dict constructer()
mydict1 = dict(name = "John", Age = 36, country = "norway")
print(mydict1)
