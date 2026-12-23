a= float(input("donner la valeur de a:"))
b= float(input("donner la valeur de b:"))
c= float(input("donner la valeur de c:"))
if a == 0 and b == 0 and c == 0:
        print("la solution de l'équation est tout les nombres réeles")
if c == 0 and b == 0:
        print("l'équation n' admet pas de solution reel")
if a == 0 and b != 0:
        Solution1 = -(c/b)
        print(" la solution de l'équation est : ", Solution1)
if a != 0:
        D = b*b - (4*a*c)
        X1 = ((-b) + (D**0.5)) / (2*a)
        X2 = ((-b) -( D**0.5)) / (2*a)
if D < 0:
     print("l'equation n'admet pas de solution")
if a != 0 and D >= 0:
           print("l'équation admet deux solution réele :[ X1 =]", X1, "[ X2 =]", X2)