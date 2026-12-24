a = 200
b = 55
c = 500                                   #and - Returns True if both statements are true
if a > b and c > b:
    print("Both Condition are true")


if a > b or a > c:                            #or - Returns True if one of the statements is true
    print("one of the condition are true")


if not b > a:                                  #not - Reverses the result, returns False if the result is true
    print("b is not greater than a")


#combining multiple operators
age = 25
student = False
discount = True
if (age < 18 or age > 65) and not student or discount:
    print("Discount Applies")


#Using parentheses to clarify
temperature = 25
raining = True
weekend = True
if (temperature > 20 and not raining) or weekend:
    print("Great day for outdoor games")


#more example
username = "Tobias"
password = "secret123"
verified = True

if username and password and verified:
    print("login successful")

else:
    print("login unsuccessful")


#range checking example
score = 85

if score >= 0 and score <= 100:
    print("valid score")
else:
    print("invalid score")
