import random


print("-------------------------------------------- pirmas----------------------------------------")
a = "jonny depp"
b = "leonardo dicaprio"

if len(a) > len(b):
     print(a)
elif len(a) < len(b):
     print(b)

print("-----------------------------------------------antras------------------------------------------")

a = "jonny depp"
b = "leonardo dicaprio"

print(a.replace('jonny', "JONNY"))
print(b.replace('leonardo', "LEONARDO"))

print("----------------------------------------------trecias--------------------------------------------")

a = str('jonny depp')
b = str('leonardo dicaprio')
c = a.split()[0][0] + a.split()[1][0] + " " + b.split()[0][0] + b.split()[1][0]
print(c)


print("----------------------------------ketvirtas-------------------------------------------")

a = str('jonny depp')
b = str('leonardo dicaprio')
c = a.split()[0][:-2] + a.split()[1][:-2] + " " + b.split()[0][-3 + -2 + -1] + b.split()[1][-1:-3]
print(c)

print("-----------------------------------penktas-----------------------------------------------")

a =  "An American in Paris"
x = a.lower()
z = x.replace("a","*")
print(z)

print("-------------------------------------SESTAS----------------------------------------------")

a = "An American in Paris"
b = "Breakfast at Tiffany's"
c = "2001: A Space Odyssey"
d = "It's a Wonderful Life"
vowels = ('a', 'e', 'i', 'o', 'u', 'A', 'I', 'E', 'O', 'U')
resulta = " "
resultb = " "
resultc = " "
resultd = " "

for char in a:
    if char not in vowels:
        resulta += char
print(resulta)

for char in b:
    if char not in vowels:
        resultb += char
print(resultb)

for char in c:
    if char not in vowels:
        resultc += char
print(resultc)

for char in d:
    if char not in vowels:
        resultd += char
print(resultd)

print("--------------------------septintas----------------------------------------------")

a = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"
print(a)



