
np1 = int(input("Digite a primeira nota:   "))
np2 = int(input("digite a segunda nota: "))
media = (np1 + np2)/2
print("a media é: ",media)
if media >= 7:
    print("aprovado")
elif media>=5:
    print("recuperação")
else:
    print("reprovado")