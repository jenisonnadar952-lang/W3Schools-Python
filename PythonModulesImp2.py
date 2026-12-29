import MyModules2

a = MyModules2.person1["age"]
print(a)


#Re-Naming a module
import MyModules2 as mx

b = mx.person1["age"]
print(b)

#Built-in Modules
import platform

x = platform.system()
print(x)

#Using dir()function
import platform

y = dir(platform)
print(y)