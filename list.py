notas =[]

for i in range(5):
    nota = float(input(f"digite a nota{i+1}:  "))
    notas.append(nota)
   
    media = sum(notas)/len(notas)
    print("a media é:", media)