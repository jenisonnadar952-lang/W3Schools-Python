#A variable is only available from inside the region it is created. This is called scope.
x = 300
def myfunc():
    x = 200
    print(x)

myfunc()  # x within the function 
print(x)  # x outside the function

#Global Keyword
def my_globe():
    global y
    y = 400

my_globe()
print(y)

z = 600

def mygol():
  global z
  z = 500

mygol()

print(z)

#Nonlocal Keyword
#If you use the nonlocal keyword, the variable will belong to the outer function:
def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x

print(myfunc1())

#my example
def games():
    a = "sudoku"

    def mygame1():
        nonlocal a
        a = "Chess"

    mygame1()
    return a

print(games())  # Chess
