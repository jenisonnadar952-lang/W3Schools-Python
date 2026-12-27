def my_function(*kids):
  print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")

def show_items(*items):
  print("this is a object " + items[2])

show_items("pen", "pencil", "eraser")

def show(*items1):
  print(items1)

values = ("cherry", "muskmelon", "orange")
show(values)
show("chess1", "chess2", "chess3")

#Ex from youtube(*args)
nums = [4, 5, 2, 8, 1, 3]

print(nums)
print(*nums)   # '*' Unpacking operator

def add(a, b, c, d):
  print(a+b+c+d)

add(4, 7, 3, 9)

def addi(*args):        #variable length arguments
  print(args)
  print(type(args))
  sum = 0
  for i in args:
    sum += i
    print(sum)

addi(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)

#Ex from youtube(*kwargs)
def myDetails(**kwargs):
  print(kwargs)
  print(type(kwargs))
  for key,value in kwargs.items():
    print(key,value)


myDetails(name = "Jenison", age = 18, course ="Bsc-IT", location = "Thane")

#what is args
def my_lol(*fun):
  print("Type:", type(fun))
  print("First arguments:", fun[0])
  print("Second arguments:", fun[1])
  print("All arguments:", fun)

my_lol("Emil", "Tobias", "Linus")

#Using *args with Regular Arguments
def ru_ruby(greeting, *names):
  for na in names:
    print(greeting, na)


print("Hello", "Emil", "Tobias", "Linus")

#Practical Example with *args

def my_calc(*numbers):
  total = 0
  for num in numbers:
    total += num
    return total

print(my_calc(1, 2, 3))
print(my_calc(10, 20, 30, 40))
print(my_calc(5))

#Finding the maximum value: it is difficult
def my_un(*numbers):
  if len(numbers) == 0:
    return None
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(my_un(3, 7, 2, 9, 1))


#Arbitrary Keyword Arguments - **kwargs
def my_key(**kid):
  print("His last name is " + kid["fname"] + kid["lname"])

my_key(fname = "Tobias", lname = "Refsnes")


#What is **kwargs?
def my_tion(**myvar):
  print("type:", type(myvar))
  print("name:", myvar["name"])
  print("age:", myvar["age"])
  print("all data:", myvar)
  print("city:", myvar["city"])

my_tion(name = "Tobias", age = 30, city = "Bergen")

#Using **kwargs with Regular Arguments
def my_det(username, **details):
  print("username:", username)
  print("Additional details:")
  for key, value in details.items():
    print(" ", key + ":", value)

my_det("emil123", age = 25, city = "Oslo", hobby = "Chess")


#Combining *args and **kwargs
def my_comb(title, *args, **kwargs):
  print("Title:", title)
  print("Positional Arguments:", args)
  print("Keyword Arguments:", kwargs)

my_comb("User Info", "Emil", "Tobias", age = 25, city = "Oslo")

#Unpacking Arguments
def my_unpack(a, b, c):
  return a + b + c

numbers = [1, 2, 3]
result = my_unpack(*numbers)
print(result)

#Unpacking Dictionaries with **
def my_gi(fname, lname):
  print("Hello:", fname, lname)


person = {"fname": "Emil", "lname": "Refsnes"}
my_gi(**person)
