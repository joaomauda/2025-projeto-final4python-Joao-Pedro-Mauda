'''
Programa: Adivinhe o Número - Versão Final
Data: 2025.12.03
Estudante: João Pedro Mauda
Fiz com auxílio do ChatGPT
'''
# Objetivo: Jogo simples onde o usuário tenta adivinhar um número secreto gerado pelo computador.
# Cada tentativa recebe dicas de "maior" ou "menor". O jogo registra tentativas e permite jogar novamente.

import random  # (Usado apenas para gerar o número aleatório — permitido e não substitui nenhum fundamento)


# 7. Sub-rotinas: Função responsável por executar o jogo.
# Explicação: Funções organizam o código, evitam repetição e deixam o programa modular.

def jogar():
    
    # 1. Variáveis e Tipos de Dados:
    # - numero_secreto: int — número aleatório para o usuário adivinhar.
    # - tentativa: int — captura o palpite do usuário.
    # - tentativas: int — conta quantas vezes o jogador tentou.

    numero_secreto = random.randint(1, 20)
    tentativas = 0
    acertou = False  # booleano indicando se o jogador venceu

    print("\n Bem-vindo ao jogo Adivinhe o Número!")
    print("Pensei em um número entre 1 e 20. Tente descobrir!\n")

    # 5. Estrutura de Repetição:
    # O laço 'while' repete até que o jogador acerte o número.
    
    while not acertou:
        
        # 3. Entrada de Dados:
        # Usando input() para capturar o palpite do jogador.
        
        tentativa = int(input("Digite seu palpite: "))
        tentativas += 1


        # 6. Estrutura de Decisão:
        # if/elif/else verificam se o palpite está certo, maior ou menor.
        
        if tentativa == numero_secreto:  
            acertou = True
        elif tentativa > numero_secreto:
            print(" Muito alto! Tente um número menor.")
        else:
            print(" Muito baixo! Tente um número maior.")

    
    # 4. Saída de Dados:
    # print() utilizado para exibir mensagem final ao usuário.
    
    print(f"\n Parabéns! Você acertou o número {numero_secreto}!")
    print(f"Você precisou de {tentativas} tentativa(s).\n")

# PROGRAMA PRINCIPAL 
# 5. Estrutura de Repetição: Mantém o menu até o usuário escolher sair.
opcao = -1  # variável de controle (int)

while opcao != 0:
    print("===== MENU PRINCIPAL =====")
    print("1 - Jogar Adivinhe o Número")
    print("0 - Sair")

    # 3. Entrada de Dados: capturando opção do usuário
    opcao = int(input("Escolha uma opção: "))

    # 6. Estrutura de Decisão: define o fluxo conforme a escolha do usuário
    if opcao == 1:
        jogar()
    elif opcao == 0:
        print("\n Encerrando o programa. Até a próxima!")
    else:
        print("\n Opção inválida! Tente novamente.\n")
        # Função de validação de CPF adaptada de chagpt.com