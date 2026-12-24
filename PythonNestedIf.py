#You can have if statements inside if statements. This is called nested if statements.

x = 15

if x > 10:
    print("above ten,")                        #the inner if statement only runs if the outer condition (x > 10) is true.
    if x > 20:
        print("also above twenty,")
    else:
        print("but not above twenty,")


#how nested if works
age = 25
liscense = True

if age >= 18:
    if liscense:
        print("You can drive")
    else:
        print("You need a driving liscense")
else:
    print("Too young to drive")


#multiple levels of Nesting
score = 74
attendence = 90
submitted = True

if score >= 60:
    if attendence >= 80:
        if submitted:
            print("Pass with good standing")
        else:
            print("Pass but missing assignment")
    else:
        print("Pass with low attendence")
else:
    print("Fail")

#nested if logical operators
#ex1
temperature = 25
is_sunny = True

if temperature > 20:
  if is_sunny:
    print("Perfect beach weather!")
  else:
  	print("It is not perfect beach weather!")

#ex2
temp = 25
sunny = True

if temp > 20 and sunny:                   #we can also use logical operators like "and"
    print("Perfect beach weather!")


#more example
#ex1
username = "Emil"
password = "python123"
active = True

if username:
    if password:
        if active:
            print("login successful")
        else:
            print("account is not active")
    else:
        print("password required")
else:
    print("username required")