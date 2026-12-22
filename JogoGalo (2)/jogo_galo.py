# Jogo do Galo 2.0: humano ou computador.


# Mostra o tabuleiro com os números das linhas e das colunas.
def mostrar_tabuleiro(tabuleiro):
    print("\n    1   2   3")
    for linha in range(3):
        print(f"{linha + 1}   {tabuleiro[linha][0]} | "
              f"{tabuleiro[linha][1]} | {tabuleiro[linha][2]}")
        if linha < 2:
            print("   ---+---+---")
    print()


# Devolve True se o jogador tem uma linha, coluna ou diagonal completa.
def verificar_vitoria(tabuleiro, jogador):
    for i in range(3):
        if (tabuleiro[i][0] == jogador and tabuleiro[i][1] == jogador
                and tabuleiro[i][2] == jogador):
            return True
        if (tabuleiro[0][i] == jogador and tabuleiro[1][i] == jogador
                and tabuleiro[2][i] == jogador):
            return True
    if (tabuleiro[0][0] == jogador and tabuleiro[1][1] == jogador
            and tabuleiro[2][2] == jogador):
        return True
    if (tabuleiro[0][2] == jogador and tabuleiro[1][1] == jogador
            and tabuleiro[2][0] == jogador):
        return True
    return False


# Devolve True se ainda houver alguma casa vazia.
def existem_casas_livres(tabuleiro):
    for linha in tabuleiro:
        if " " in linha:
            return True
    return False


# Mostra as vitórias, derrotas e empates de cada jogador.
def mostrar_resultados(vitorias_x, vitorias_o, empates):
    print("\n--- Resultados acumulados ---")
    print("Partidas realizadas:", vitorias_x + vitorias_o + empates)
    print(f"Jogador X: {vitorias_x} vitórias, {vitorias_o} derrotas e "
          f"{empates} empates.")
    print(f"Jogador O: {vitorias_o} vitórias, {vitorias_x} derrotas e "
          f"{empates} empates.")


# Minimax: experimenta todas as jogadas até ao fim do jogo.
# Valor 1 = jogador_max ganha, -1 = perde, 0 = empate.
# Na vez do jogador_max escolhe o valor maior, na vez do adversário o menor
# (supõe que o adversário também joga sempre o melhor possível).
def minimax(tabuleiro, maximizar, jogador_max, jogador_min):
    if verificar_vitoria(tabuleiro, jogador_max):
        return 1
    if verificar_vitoria(tabuleiro, jogador_min):
        return -1
    if not existem_casas_livres(tabuleiro):
        return 0

    if maximizar:
        jogador = jogador_max
        melhor_valor = -2
    else:
        jogador = jogador_min
        melhor_valor = 2

    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == " ":
                tabuleiro[linha][coluna] = jogador
                valor = minimax(tabuleiro, not maximizar, jogador_max,
                                jogador_min)
                # Desfaz a jogada de teste.
                tabuleiro[linha][coluna] = " "
                if maximizar:
                    melhor_valor = max(melhor_valor, valor)
                else:
                    melhor_valor = min(melhor_valor, valor)
    return melhor_valor


# Devolve (linha, coluna) da casa livre com o melhor valor do minimax.
def jogada_computador(tabuleiro, jogador):
    if jogador == "X":
        adversario = "O"
    else:
        adversario = "X"

    melhor_valor = -2
    melhor_jogada = None
    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == " ":
                tabuleiro[linha][coluna] = jogador
                valor = minimax(tabuleiro, False, jogador, adversario)
                tabuleiro[linha][coluna] = " "
                if valor > melhor_valor:
                    melhor_valor = valor
                    melhor_jogada = (linha, coluna)
    return melhor_jogada


# Pede o modo de jogo e repete as partidas.
def main():
    vitorias_x = 0
    vitorias_o = 0
    empates = 0
    nova_partida = "s"

    while nova_partida == "s":
        print("\n1 - Humano (X) vs Humano (O)")
        print("2 - Humano (O) vs Computador (X)")
        print("3 - Computador (X) vs Computador (O)")
        modo = input("Modo de jogo: ")

        tabuleiro = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
        jogador = "X"
        jogadas = 0
        mostrar_tabuleiro(tabuleiro)

        while jogadas < 9:
            print(f"Vez do jogador {jogador}")

            if modo == "1" or (modo == "2" and jogador == "O"):
                # Verifica se os valores introduzidos são inteiros.
                try:
                    linha = int(input("Linha (1 a 3): "))
                    coluna = int(input("Coluna (1 a 3): "))
                except ValueError:
                    print("Introduza apenas números inteiros.")
                    continue

                # Valida as coordenadas antes de aceder ao tabuleiro.
                if linha < 1 or linha > 3 or coluna < 1 or coluna > 3:
                    print("Posição inválida. A linha e a coluna devem "
                          "estar entre 1 e 3.")
                    continue

                linha = linha - 1
                coluna = coluna - 1
                if tabuleiro[linha][coluna] != " ":
                    print("Essa posição já está ocupada.")
                    continue
            else:
                linha, coluna = jogada_computador(tabuleiro, jogador)
                print(f"O computador jogou na linha {linha + 1}, "
                      f"coluna {coluna + 1}.")

            tabuleiro[linha][coluna] = jogador
            jogadas += 1
            mostrar_tabuleiro(tabuleiro)

            if verificar_vitoria(tabuleiro, jogador):
                print(f"O jogador {jogador} venceu!")
                if jogador == "X":
                    vitorias_x += 1
                else:
                    vitorias_o += 1
                break
            elif jogadas == 9:
                print("O jogo terminou empatado.")
                empates += 1
            elif jogador == "X":
                jogador = "O"
            else:
                jogador = "X"

        mostrar_resultados(vitorias_x, vitorias_o, empates)
        nova_partida = input("\nJogar novamente? (s/n): ")

    print("Jogo terminado.")


if __name__ == "__main__":
    main()
