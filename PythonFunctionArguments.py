def my_function(fname):
    print(fname +" " + "nadar")

my_function("Jenison")
my_function("Jones")
my_function("Simson")

#Parameters vs Arguments
#def my_function(name): name is a parameter
#def my_function("emil"): emil is a arguments

#Number of Arguments
#This function expects 2 arguments, and gets 2 arguments::
def my_lol(fname, lname):
    print(fname + " " + lname)

my_lol("jenison","moses")


#default parameters values
def my_name(name = "friend"):    #here friend is assign as a defualt argument to name when we don't mention arguments while call
    print("Hello", name)

my_name("jenison")
my_name("jones")
my_name("simson")
my_name()

def my_country(country = "Norway"):   # here norway is default argument
    print("I am from", country)

my_country("luxemberg")
my_country()
my_country("india")


#Keyword arguments and postional arguments
#You can send arguments with the key = value syntax.
def my_animal(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)

my_animal("dog", "brody")                     #postional arguments
my_animal(animal = "dog", name = "buddy")     #keyword arguments

#mixing positional and keyword arguments
def my_sad(animal, name, age):
    print("I have a", age, "year old", animal, "named", name)

my_sad("dog", name = "Jack", age = 5)

#passing different data types
#sending a list as an argument
def my_fool(fruits):
    for f in fruits:
        print(f)
    print(fruits)

my_fruits = ["apple", "blueberry", "mango"]
my_fool(my_fruits)

#sending a dictionary as an arguments
def my_dict(person):
    print("Name :", person["name"])
    print("Age :", person["age"])
    print(person)

forish = {
    "name": "jenison",
    "age": "18"
}
my_dict(forish)

#return values
def my_func(x, y):
    return x + y

result = my_func(4, 8)
print(result)

#Returning Different Data Types
def my_c():
    return ["mango", "grapes", "blueberry"]

fruits = my_c()
print(fruits[0])
print(fruits[1])
print(fruits[2])

def my_calc():
    return (10, 20)

x, y = my_calc()
print("x:",x)
print("y:",y)

#positional-only arguments
def my_function(name, /):  #Without the , / you are actually allowed to use keyword arguments even if the function expects positional arguments:
  print("Hello", name)

my_function("Emil")

#Keyword-Only Arguments
def my_function(*, name):  #Without *,, you are allowed to use positional arguments even if the function expects keyword arguments:
  print("Hello", name)

my_function(name = "Emil")

#Combining Positional-Only and Keyword-Only
def my_comb(a, b, /, *, c, d):
    return a + b + c + d

result = my_comb(5, 10, c = 15, d = 20)
print(result)