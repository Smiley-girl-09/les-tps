X=float(input("Enter a natural number X: "))
N=int(input("enter a natural number N: "))
P=1
for i in range(1, N+1):
    P=X*P
    while X!=0 and X<0 and N<0 and N!=0:
        X=float(input("Enter a natural number X: "))
        N=int(input("enter a natural number N: "))
print(f"le resultat est: {P}")