import math

ism = input("ismingizni kiriting: ")

familiya = input("familiyangizni kiriting: ")

b = ism.upper()
print("ismingiz:",b,familiya, sep="$")

num = int(input("1-sonni kiriting: "))
num2 = int(input("2-sonni kiriting: "))
num3 = int(input("3-sonni kiriting: "))

a = int(num+num2+num3 *3)
b = int(num+num2+num3 /3)

print("bularni kopaytmasi:",a,"ortacha qiymat:",b)

son = int(input("son kiriting: "))   

if a <= (0):
    print("bu manfiy son")
elif a >= (0):
    print("bu musbat son")

a = float(input("ballni kiriting: "))

if a == (5):
    print("bu A")
elif a == (4):
    print("bu B")
elif a == (3):
    print("bu C")
elif a == (2):
    print("bu D")
elif a == (1):
    print("bu F")
else:
    print("ball no tog'ri")
