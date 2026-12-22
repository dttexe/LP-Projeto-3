# Gráficos e CSV com dados económicos do Banco de Portugal (BPstat).
import csv
import os
import matplotlib.pyplot as plt

# Pasta onde está este ficheiro. Assim as pastas dados e saidas são encontradas 
PASTA = os.path.dirname(os.path.abspath(__file__))

# Nomes das séries no BPstat, pela ordem C, I, G, X, M e PIB.
SERIES_PIB = [
    "Consumo privado a preços correntes, valores anuais",
    "Formação bruta de capital a preços correntes, valores anuais",
    "Consumo público a preços correntes, valores anuais",
    "Exportações de bens e serviços a preços correntes, valores anuais",
    "Importações de bens e serviços a preços correntes, valores anuais",
    "PIB a preços de mercado a preços correntes, valores anuais",
]
LEGENDAS_PIB = ["C - Consumo privado", "I - Investimento",
                "G - Consumo público", "X - Exportações",
                "M - Importações", "PIB (D)"]


# Lê o CSV do BPstat para um dicionário {nome da série: {ano: valor}}.
# O BPstat usa ";" e a codificação latin-1.
def ler_ficheiro(caminho):
    series = {}
    with open(caminho, encoding="latin-1") as ficheiro:
        leitor = csv.reader(ficheiro, delimiter=";")
        next(leitor)
        for linha in leitor:
            nome = linha[1]
            ano = int(linha[4][:4])
            if nome not in series:
                series[nome] = {}
            series[nome][ano] = float(linha[5])
    return series


# Anos do intervalo que existem em todas as séries escolhidas.
def anos_comuns(series, nomes, ano_inicial, ano_final):
    anos = []
    for ano in range(ano_inicial, ano_final + 1):
        existe = True
        for nome in nomes:
            if ano not in series[nome]:
                existe = False
        if existe:
            anos.append(ano)
    return anos


# Grava o cabeçalho e as linhas num ficheiro CSV.
def gravar_csv(caminho, cabecalho, linhas):
    # utf-8-sig para o Excel mostrar bem os acentos.
    with open(caminho, "w", encoding="utf-8-sig", newline="") as ficheiro:
        escritor = csv.writer(ficheiro, delimiter=";")
        escritor.writerow(cabecalho)
        for linha in linhas:
            escritor.writerow(linha)
    print(f"CSV gravado em {caminho}")


# tipo "1" = gráfico de linhas, outro valor = gráfico de barras.
def desenhar_grafico(caminho, titulo, anos, legendas, colunas, tipo):
    plt.figure(figsize=(11, 6))
    largura = 0.8 / len(colunas)
    for i in range(len(colunas)):
        if tipo == "1":
            plt.plot(anos, colunas[i], marker="o", label=legendas[i])
        else:
            # Desloca as barras de cada série para ficarem lado a lado.
            posicoes = [ano - 0.4 + largura * (i + 0.5) for ano in anos]
            plt.bar(posicoes, colunas[i], width=largura, label=legendas[i])
    plt.title(titulo)
    plt.xlabel("Ano")
    plt.ylabel("Milhões de euros")
    plt.grid(alpha=0.3)
    plt.legend(fontsize=8)
    plt.savefig(caminho)
    plt.close()
    print(f"Gráfico gravado em {caminho}")


# Calcula D = C + I + G + X - M e compara com o PIB publicado.
def analisar_pib(series, ano_inicial, ano_final, tipo):
    anos = anos_comuns(series, SERIES_PIB, ano_inicial, ano_final)
    colunas = [[], [], [], [], [], []]
    linhas = []
    print(f"\n{'Ano':<6}{'C':>11}{'I':>11}{'G':>11}{'X':>11}{'M':>11}"
          f"{'D':>11}")

    for ano in anos:
        valores = []
        for i in range(6):
            valores.append(series[SERIES_PIB[i]][ano])
            colunas[i].append(series[SERIES_PIB[i]][ano])

        consumo, investimento, gastos, exportacoes, importacoes, pib = valores
        despesa = consumo + investimento + gastos + exportacoes - importacoes

        print(f"{ano:<6}{consumo:>11.2f}{investimento:>11.2f}"
              f"{gastos:>11.2f}{exportacoes:>11.2f}{importacoes:>11.2f}"
              f"{despesa:>11.2f}")
        linhas.append([ano] + valores
                      + [round(despesa, 3), round(despesa - pib, 3)])

    nome_saida = os.path.join(PASTA, "saidas",
                              f"pib_despesa_{ano_inicial}_{ano_final}")
    gravar_csv(nome_saida + ".csv",
               ["Ano", "C", "I", "G", "X", "M", "PIB BPstat",
                "D = C+I+G+X-M", "D - PIB"],
               linhas)
    desenhar_grafico(nome_saida + ".png",
                     "PIB na ótica da despesa: D = C + I + G + X - M",
                     anos, LEGENDAS_PIB, colunas, tipo)


# Grava em CSV e em gráfico só as séries e os anos escolhidos.
def analisar_series(series, ano_inicial, ano_final, tipo):
    todas = list(series)
    for i in range(len(todas)):
        print(f"{i + 1} - {todas[i]}")
    texto = input("Números das séries, separados por vírgulas: ")
    nomes = []
    for parte in texto.split(","):
        nomes.append(todas[int(parte) - 1])

    anos = anos_comuns(series, nomes, ano_inicial, ano_final)
    colunas = []
    for nome in nomes:
        valores = []
        for ano in anos:
            valores.append(series[nome][ano])
        colunas.append(valores)

    linhas = []
    for i in range(len(anos)):
        linha = [anos[i]]
        for valores in colunas:
            linha.append(valores[i])
        linhas.append(linha)

    nome_saida = os.path.join(PASTA, "saidas",
                              f"series_{ano_inicial}_{ano_final}")
    gravar_csv(nome_saida + ".csv", ["Ano"] + nomes, linhas)
    desenhar_grafico(nome_saida + ".png", "Séries do BPstat", anos, nomes,
                     colunas, tipo)


# Pede o ficheiro, a análise, os anos e o tipo de gráfico.
def main():
    nome_ficheiro = input("Nome do ficheiro CSV (na pasta dados): ")
    if not nome_ficheiro.endswith(".csv"):
        nome_ficheiro = nome_ficheiro + ".csv"
    series = ler_ficheiro(os.path.join(PASTA, "dados", nome_ficheiro))

    print("1 - Análise do PIB na ótica da despesa (D = C + I + G + X - M)")
    print("2 - Gráfico e CSV de séries escolhidas")
    analise = input("Escolha a análise (1 ou 2): ")
    ano_inicial = int(input("Ano inicial: "))
    ano_final = int(input("Ano final: "))
    tipo = input("Tipo de gráfico (1 - linhas, 2 - barras): ")

    if analise == "1":
        analisar_pib(series, ano_inicial, ano_final, tipo)
    else:
        analisar_series(series, ano_inicial, ano_final, tipo)


if __name__ == "__main__":
    main()
