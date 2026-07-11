Basico = list(range(1, 101))
print(Basico)


MultiplesDe2 = list(range(2, 501, 2))
print(MultiplesDe2)


for VanillaIce in range(1, 101):
    if VanillaIce % 10 == 0:
        print("baby")
    elif VanillaIce % 5 == 0:
        print("ice ice")
    else:
        print(VanillaIce)


suma = 0
for i in range(0, 500001, 2):
    suma += i
print(suma)


for CuentaAtras in range(2024, 0, -3):
    print(CuentaAtras)


numInicial = 80
numFinal = 90
multiplo = 2

for ContadorDinamico in range(numInicial, numFinal + 1):
    if ContadorDinamico % multiplo == 0:
        print(ContadorDinamico)