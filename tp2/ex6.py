A=int(input("entrez un entier strictement positif A: "))
B=int(input("entrez un entier strictement positif B: "))
if A % B == 0:
    print(f"{A} est divisible par {B}")
else:
    print(f"{A} n'est pas divisible par {B}")