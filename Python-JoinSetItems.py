#Union method
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1.union(set2)
print(set3)

set4 = {"a", "b", "c"}
set5 = {1, 2, 3}
set6 = set4 | set5   #union operator
print(set6)

#join multiple sets
st1 = {"a", "b", "c"}
st2 = {1, 2, 3}
st3 = {"John", "Elena"}
st4 = {"apple", "bananas", "cherry"}
myset = st1.union(st2, st3, st4)
print(myset)

se1 = {"a", "b", "c"}
se2 = {1, 2, 3}
se3 = {"John", "Elena"}
se4 = {"apple", "bananas", "cherry"}
myset2 = se1 | se2 | se3 | se4        #union operator
print(myset2)

#Join a Set and a Tuple
#The union() method allows you to join a set with other data types, like lists or tuples.
x = {"a", "b", "c"}
y = (1, 2, 3)
z = x.union(y)
print(z)


#Update method
#Update method just updates the existing sets ,but union method joins both sets and creates a new one
sol1 = {"a", "b" , "c"}
sol2 = {1, 2, 3}
sol1.update(sol2)
print(sol1)

#intersection method
s1 = {"apple", "banana", "cherry"}
s2 = {"google", "microsoft", "apple"}
s3 = s1.intersection(s2)              #keeps only the duplicate value from the both sets
print(s3)

e1 = {"apple", "banana", "cherry"}
e2 = {"google", "microsoft", "apple"}
e3 = e1 & e2                         #intersection operator
print(e3)

#intersection_update method
#The intersection_update() method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set.
t1 = {"apple", "banana", "cherry"}
t2 = {"google", "microsoft", "apple"}
t1.intersection(t2)
print(t1)

#Ex2
a = {1, 2, 3}
b = {2, 3, 4}

result = a.intersection(b)
print(result)  # {2, 3}
print(a)       # {1, 2, 3} — unchanged

a.intersection_update(b)
print(a)       # {2, 3} — changed

#Ex3 of True,1 and False,0
fol1 = {"apple", 1,  "banana", 0, "cherry"}
fol2 = {False, "google", 1, "apple", 2, True}
fol3 = fol1.intersection(fol2)
print(fol3)

#difference method
nor1 = {"apple", "banana", "cherry"}
nor2 = {"google", "microsoft", "apple"}
nor3 = nor1.difference(nor2)
print(nor3)                       #here apple is repeated thats why it is included and google and microsoft in not include because it not in nor1

a = {1, 2, 3}
b = {3, 4}
c = a - b 
print(c)