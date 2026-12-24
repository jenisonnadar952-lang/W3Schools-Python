#Elif condition is like if the previous conditions were not true then try this condition.
a = 33
b = 33
if b > a:
    print("b is greater than a")   #if this conditions results to we can check elif condition to try out more conditions.
elif b == a:
    print("b is equals to a")


#Multiple elif statement
score = 75

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")      # all conditions were tested but the Grade C condition was true
elif score >= 70:
    print("Grade C")
elif score >= 60:
    print("Grade D") # this statement was skipped as soon as previous one results to be true


age = 25

if age < 13:
    print("you are a child")
elif age < 20:
    print("you are a teenager")
elif age < 65:
    print("you are an adult")
elif age >= 65:
    print("you are a senior")

#elif is used to check multiple conditions

day = 5

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")


