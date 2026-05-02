print("welcome to Saturday class week 4")
print(5 > 3)
print(5 < 3)
print(5==3)
print(5==5)
print(5!=3)
print("apple" < "banana")
age = 20
raining = False
is_girl = True
if age >= 20 and is_girl:
    print("na for yarn am")
if age <= 19 or is_girl:
    print("na for yarn am")
if age >= 20 or is_girl:
    print("na for yarn am")

if not raining:
    print("go outside")

#learning about if statement
score = 91
if score >= 50:
    print("you pass")
# learning about else
if score >= 50:
    print("you pass")
else:
    print("you fail")

#learning about elif
if score >= 91:
    print("A")
elif score >= 80 or score >= 89:
    print("B")
elif score >= 70 or score >= 79:
    print("C")
elif score >= 60 or score >= 69:
    print("D")
else:
    print("F")

#learning about nested if
if score >= 90:
    print("A")
    if score ==91:
        print("u get 91")

elif score >= 80 or score >= 89:
    print("B")
    if score ==81:
        print("u get 81")
elif score >= 70 or score >= 79:
    print("C")
    if score ==71:
        print("u get 71")
elif score >= 60 or score >= 69:
    print("D")

else:
    print("F")
