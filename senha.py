senha ="1234"
while True:
        senha_teste = input("digte a senha:")
        if senha_teste == senha:
            print("acesso permitido")
            break
        else:
            print("senha incorreta")