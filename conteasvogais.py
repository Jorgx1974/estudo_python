
palavra = input("digite uma palavra:")
vogais = "aeiouaeiou"
contador = 0
for letra in palavra:
    if letra in vogais:
        contador += 1
        print(f"vogal {contador}: {letra}")
        