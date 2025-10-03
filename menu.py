
opc = input("1 - ola \n 2- somar dois numeros \n 3- sair \n")
while True:
    if opc == "1":
        print("ola")
        break
    elif opc == "2":
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite outro numero:"))
        print("a soma é:", n1 + n2)
        break
    elif opc == "3":
        print("saindo...")
        break
    else:
        opc = input("opcão invalido, tente novamente:")
        