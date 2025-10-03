import random

# Lista de palavras possíveis
palavras = ["python", "computador", "programacao", "jogo", "internet"]

# Escolher palavra aleatória
palavra_secreta = random.choice(palavras)

# Lista com _ no lugar das letras
progresso = ["_"] * len(palavra_secreta)

# Bonequinho da forca (7 estágios)
forca = [
    """
     ------
     |    |
          |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
     |    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    /     |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    / \\   |
          |
    =========
    """
]

# Número de tentativas (erros possíveis)
tentativas = len(forca) - 1
erros = 0
letras_usadas = []

print("=== JOGO DA FORCA ===")

while erros < tentativas and "_" in progresso:
    print(forca[erros])  # Mostrar boneco atual
    print("\nPalavra:", " ".join(progresso))
    print(f"Tentativas restantes: {tentativas - erros}")
    print("Letras usadas:", ", ".join(letras_usadas))
    
    letra = input("Digite uma letra: ").lower()
    
    if letra in letras_usadas:
        print("⚠️ Você já tentou essa letra!")
        continue
    
    letras_usadas.append(letra)
    
    if letra in palavra_secreta:
        for i, l in enumerate(palavra_secreta):
            if l == letra:
                progresso[i] = letra
        print("✅ Boa! A letra existe na palavra.")
    else:
        erros += 1
        print("❌ Errou! Essa letra não está na palavra.")
    
# Resultado final
print(forca[erros])  # Mostrar forca final

if "_" not in progresso:
    print("\n🎉 Parabéns! Você venceu! A palavra era:", palavra_secreta)
else:
    print("\n💀 Você perdeu! A palavra era:", palavra_secreta)
