i = 1
while i < 6:
    print(i)
    i += 1

#the break statement
a = 1
while a < 6:
  print(a)
  if a == 3:
    break
  a += 1

#the continue statement
j = 0
while j < 8:
   j += 1
   if j == 3:              #number 3 will be skipped
      continue
   print(j)

#the else statement
#With the else statement we can run a block of code once when the condition no longer is true:
b = 1
while b < 9:
   print(b)
   b += 1
else:
   print("the statement is no longer less than 9")
    
