#ex
a = 1             #integer
b = 2.8           #float
c = 1j            #complex

print(type(a))
print(type(b))
print(type(c))

#int
x = 3
y = 23879423
z = -98374

print(type(x))
print(type(y))
print(type(z))

#float
m = 1.10
n = 1.0
o = -35.59

print(type(m))
print(type(n))
print(type(o))

#scientific numbers with an 'e'
u = 35e3
v = 12E4
w = -87.7e100

print(type(u))
print(type(v))
print(type(w))

#Complex
e = 3+5j
f = 5j
g = -5j

print(type(e))
print(type(f))
print(type(g))

#Type conversion

i = 8      #int
j = 9.3    #float
k = 7j     #complex

q = float(i)
r = int(j)
s = complex(k)

print(q)
print(r)
print(s)

print(type(q))
print(type(r))
print(type(s))

#Random numbers
import random
print(random.randrange(1, 10))