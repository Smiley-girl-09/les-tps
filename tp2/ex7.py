nom1=input("Nom 1:")
age1=int(input("age 1:"))
nom2=input("Nom 2:")
age2=int(input("age 2:"))
nom3=input("Nom 3:")
age3=int(input("age 3:"))
if age1 >= age2 and age1 >= age3:
    plus_age=nom1
elif age2 >= age1 and age2 >= age3:
    plus_age=nom2
else:
    plus_age=nom3
print("la personne le plus agee est:", plus_age)