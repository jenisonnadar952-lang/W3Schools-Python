#strings
print("hello")
print('hello')

#Quotes inside quotes
print("It's alright")
print("He is 'Johnny'")
print('He is "rohan"')

#assign string to a variabe
a = "Jenison"
print(a)

#Multiline string
b = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""            #we can also use three single quotes
print(b)

#strings are arrays
c = "Hello"
print(c[0])
print(c[2])

#string length
d = "jenison moses"
print(len(d))

#Check string
sentence = "The best things in life are free!"
print("free" in sentence)
print("python" in sentence)

#using if statement with "in" in to check string
txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")


lol = "The best things in life are free!"
print("expensive" not in lol)

#using if statement with "Not in" in to check string
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")