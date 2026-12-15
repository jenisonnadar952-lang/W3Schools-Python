#Ex
x = "awesome"

def myfunc():
    print("Python is " + x)  

myfunc()

#Ex
a = "awesome"

def myleg():
    a = "fantastic"
    print("Python is " + a)

myleg()

print("python is " + a)

#The global keywords

def myhand():
    global d
    d = "Good"

myhand()

print("Python is " + d)

e = "glorious"

def myhead():
    global e
    e = "wonderful"

myhead()

print("python is " + e)