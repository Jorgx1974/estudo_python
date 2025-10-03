# Torre de Hanói com 3 discos (sem def, só if/else e prints)

n = 3  # quantidade de discos fixa
origem = "A"
auxiliar = "B"
destino = "C"

# Como sabemos que para 3 discos são sempre 7 movimentos,
# fazemos a sequência manualmente com if/else.

movimento = 1

while movimento <= 7:
    if movimento == 1:
        print("Mover disco 1 de A para C")
    elif movimento == 2:
        print("Mover disco 2 de A para B")
    elif movimento == 3:
        print("Mover disco 1 de C para B")
    elif movimento == 4:
        print("Mover disco 3 de A para C")
    elif movimento == 5:
        print("Mover disco 1 de B para A")
    elif movimento == 6:
        print("Mover disco 2 de B para C")
    elif movimento == 7:
        print("Mover disco 1 de A para C")

    movimento += 1
