#Function 'def' keyword
def my_function():                            #block of function code
  print("Hello from a function")

my_function()             #calling a function
my_function()
my_function()                #we can also call function multiple times


#example1
#Without functions - repetitive code:
temp1 = 77
celsius1 = (temp1 - 32) * 5 / 9
print(celsius1)

temp2 = 95
celsius2 = (temp2 - 32) * 5 / 9
print(celsius2)

temp3 = 50
celsius3 = (temp3 - 32) * 5 / 9
print(celsius3)

#example2
#With functions - reusable code:
def fahern_to_celsius(fahrenheit):
  return (fahrenheit - 32) * 5/9
print(fahern_to_celsius(77))
print(fahern_to_celsius(95))
print(fahern_to_celsius(50))

#Return Values
def get_greeting():
  return "hello from python"

print(get_greeting())
message = get_greeting()   #because of 'return' we can also assign the function
print(message)


#The pass statement
def my_python():
  pass