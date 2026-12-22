# Reserva de lugares nas 5 salas de cinema do Centro Comercial.
import sala
import resumo


# As 5 salas: nome, filas, cadeiras por fila e preço do bilhete.
def criar_salas():
    return [
        sala.criar_sala("Sala 1", 15, 10, 7.50),
        sala.criar_sala("Sala 2", 10, 12, 6.50),
        sala.criar_sala("Sala 3", 8, 8, 9.00),
        sala.criar_sala("Sala 4", 12, 14, 7.00),
        sala.criar_sala("Sala 5", 20, 16, 8.50),
    ]


# O utilizador indica as filas, as cadeiras e o preço de cada sala.
def configurar_salas():
    salas = []
    for numero in range(1, 6):
        print(f"\n--- Sala {numero} ---")
        filas = int(input("Número de filas: "))
        cadeiras = int(input("Cadeiras por fila (no máximo 26): "))
        preco = float(input("Preço do bilhete (€): "))
        salas.append(sala.criar_sala(f"Sala {numero}", filas, cadeiras,
                                     preco))
    return salas


# Mostra a lista das salas e devolve a sala escolhida.
def escolher_sala(salas):
    for i in range(len(salas)):
        print(f"{i + 1} - {salas[i]['nome']} ({salas[i]['filas']} filas, "
              f"{salas[i]['cadeiras']} cadeiras, {salas[i]['preco']:.2f} €)")
    numero = int(input("Sala: "))
    return salas[numero - 1]


# Pede os dados da reserva e só reserva se os lugares forem válidos.
def fazer_reserva(salas):
    sala_escolhida = escolher_sala(salas)
    print("1 - 15h00   2 - 18h00   3 - 21h00")
    hora = sala.HORARIOS[int(input("Sessão: ")) - 1]
    lugares = sala_escolhida["sessoes"][hora]
    sala.mostrar_lugares(lugares)

    # A fila e a letra da cadeira passam a índices das listas.
    fila = int(input("Fila: ")) - 1
    if fila < 0 or fila >= sala_escolhida["filas"]:
        print("Essa fila não existe.")
        return

    inicio = sala.LETRAS.index(input("Primeira cadeira: ").upper())
    quantidade = int(input("Quantos lugares? "))

    if inicio + quantidade > sala_escolhida["cadeiras"]:
        print("A reserva passa do fim da fila.")
    elif sala.reservar(lugares, fila, inicio, quantidade):
        valor = quantidade * sala_escolhida["preco"]
        print(f"Reserva feita: {sala_escolhida['nome']}, {hora}, "
              f"fila {fila + 1}. Valor a pagar: {valor:.2f} €")
    else:
        print("Reserva não feita: há lugares ocupados.")


# Cria as salas e repete o menu até o utilizador escolher sair.
def main():
    resposta = input("Usar as salas pré-definidas (p) ou configurar (c)? ")
    if resposta == "c":
        salas = configurar_salas()
    else:
        salas = criar_salas()

    opcao = ""
    while opcao != "4":
        print("\n1 - Reservar lugares")
        print("2 - Ocupação e receita de uma sala")
        print("3 - Ocupação e receita do Centro Comercial")
        print("4 - Sair")
        opcao = input("Opção: ")

        if opcao == "1":
            fazer_reserva(salas)
        elif opcao == "2":
            resumo.mostrar_resumo_sala(escolher_sala(salas))
        elif opcao == "3":
            resumo.mostrar_resumo_centro(salas)


if __name__ == "__main__":
    main()
