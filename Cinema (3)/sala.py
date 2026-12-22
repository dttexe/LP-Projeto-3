# Funções para criar uma sala, mostrar e reservar lugares.
LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
HORARIOS = ("15h00", "18h00", "21h00")


# Cada sala é um dicionário. Em "sessoes" cada hora tem a sua lista de filas, e cada lugar é 0 (livre) ou 1 (ocupado).
def criar_sala(nome, filas, cadeiras, preco):
    sessoes = {}
    for hora in HORARIOS:
        lugares = []
        for fila in range(filas):
            lugares.append([0] * cadeiras)
        sessoes[hora] = lugares
    return {"nome": nome, "filas": filas, "cadeiras": cadeiras,
            "preco": preco, "sessoes": sessoes}


# Mostra os lugares de uma sessão: . é livre e O é ocupado.
def mostrar_lugares(lugares):
    cabecalho = "         "
    for i in range(len(lugares[0])):
        cabecalho = cabecalho + LETRAS[i] + " "
    print("\n" + cabecalho)

    for fila in range(len(lugares)):
        texto = ""
        for lugar in lugares[fila]:
            if lugar == 0:
                texto = texto + ". "
            else:
                texto = texto + "O "
        print(f"Fila {fila + 1:02d}: {texto}")
    print()


# Reserva lugares seguidos na mesma fila.
# Devolve False (e não reserva nada) se algum lugar já estiver ocupado.
def reservar(lugares, fila, inicio, quantidade):
    for cadeira in range(inicio, inicio + quantidade):
        if lugares[fila][cadeira] == 1:
            return False
    for cadeira in range(inicio, inicio + quantidade):
        lugares[fila][cadeira] = 1
    return True
