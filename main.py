
senha_secreta = "python123"

while True:
    
    entrada = input("Digite a senha para acessar o sistema: ")

    
    if entrada == senha_secreta:
        print(" Acesso concedido! Bem-vindo.")
        break 
    else:
        print(" Senha incorreta. Tente novamente.")

print("Programa finalizado.")