from time import sleep

# Entrada do tempo pelo usuário
t = input("Digite o tempo (em segundos): ")

# Validação da entrada
if t.isdigit():
    t = int(t)
    if t <=0:
        print("Digite um número maior que 0.")
        quit()
else:
    print("\033[31mEntrada inválida! \nPor favor, digite um número...\033[m")
    quit()

    # Contagem rgressiva
while t:
    minutes, seconds = divmod(t, 60)
    timer = "{:02d}:{:02d}".format(minutes, seconds)
    print(timer, end= "\r")
    sleep(1)
    t = t - 1

# Finalização do tempo
print("\033[31mTEMPO ACABOU!\033[m")