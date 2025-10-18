nome = input('Digite Seu Nome: ')
print("Seja Bem Vindo Jogador(a): {}".format(nome))

nivel = int(input('Escolha o seu nível de dificuldade (Fácil (1), Médio (2) e Dificil (3) ): '))

respCerta = 10

chances = 0

tentativa = 0
    
if nivel == 1:
    chances = 30
    perde = 10
elif nivel == 2:
    chances = 15
    perde = 20
elif nivel == 3:
    chances = 5
    perde = 50

print("Nivel Escolhido: Fase {}, você tem {} tentativas".format(nivel, chances))  

pontos = 100
for rodada in range(1, chances + 1):
    print('Tentativa {} de {} '.format(rodada, chances))
    tentativa = int(input('Tente advinhar o Número certo: '))
    print('você digitou:', tentativa)


    if tentativa==respCerta:
        print('Parabéns Você Acertou!!!')
        print("Sua Pontuação final é {}".format(pontos))
        break
    else:
        pontos -= perde
        if pontos <= 0:
            print("Você Perdeu todos os pontos")
            print("O Número secreto era {}".format(respCerta))
            break
        if tentativa < respCerta:
            print("Tente um numero maior.")
            print("Sua Pontuação atual: {}".format(pontos))
        else:
            print("tente um numero menor.")
            print("Sua Pontuação atual: {}".format(pontos))


