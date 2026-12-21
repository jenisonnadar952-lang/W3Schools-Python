#accessing items
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["model"])

#get method
x = thisdict.get("year")
print(x)

#get keys
y =  thisdict.keys()
print(y)

#ex
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

z = car.keys()
car["color"] = "white"
print(car)

#Get values 
#value method
car1 = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
a = car1.values()
car1["year"] = 2020
print(a)

#get items
#item method
car2 = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
b = car2.items()
car2["year"] = 2002
print(b)

