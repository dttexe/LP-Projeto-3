# Contas da ocupação e da receita das salas.


# Conta os lugares com 1 (ocupados) numa sessão.
def contar_ocupados(lugares):
    ocupados = 0
    for fila in lugares:
        for lugar in fila:
            if lugar == 1:
                ocupados = ocupados + 1
    return ocupados


# Mostra a ocupação e a receita de cada sessão e devolve a receita total
# da sala. A receita é lugares ocupados x preço do bilhete.
def mostrar_resumo_sala(sala):
    lotacao = sala["filas"] * sala["cadeiras"]
    total = 0
    print(f"\n{sala['nome']}: {lotacao} lugares, "
          f"bilhete a {sala['preco']:.2f} €")

    for hora in sala["sessoes"]:
        ocupados = contar_ocupados(sala["sessoes"][hora])
        receita = ocupados * sala["preco"]
        total = total + receita
        print(f"  {hora}: {ocupados} ocupados "
              f"({ocupados / lotacao * 100:.2f}%), receita {receita:.2f} €")

    print(f"  Total da sala: {total:.2f} €")
    return total


# Mostra o resumo de todas as salas e soma as receitas.
def mostrar_resumo_centro(salas):
    total = 0
    for sala in salas:
        total = total + mostrar_resumo_sala(sala)
    print(f"\nTotal do Centro Comercial: {total:.2f} €")
