
while True:

    import random

    numero = random.randint(1,3)

    print ("Digite uma jogada:")
    print ("{1}Pedra:")
    print ("{2}Papel:")
    print ("{3}Tesoura:")
    jogada = int(input("Digite a jogada desejada:"))

    if (numero == 1):
        resultado = "Pedra"
    elif (numero == 2):
        resultado = "Papel"
    else:
        resultado = "Tesoura"


    if (jogada == 1) and (numero == 1) or (jogada == 1) and (numero == 3) or (jogada == 2) and (numero == 1) or (jogada == 2) and (numero == 2) or (jogada == 3) and (numero == 2) or (jogada == 3 ) and (numero == 3):
        print ("Você ganhou, o computador escolheu: ",resultado)
    else:
        print ("Você perdeu, o computador escolheu: ",resultado)

    pergunta = input("Continuar?")
    if (pergunta != "Sim"):
        print ("encerrando....")
        break


