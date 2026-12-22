# Compara os resultados da MyMath com os da biblioteca math.
import math 
import mymath


# Mostra o valor da MyMath, o valor da math e a diferença entre elas.
def comparar(nome, valor_mymath, valor_math):
    erro = abs(valor_mymath - valor_math)
    print(f"{nome:<6}{valor_mymath:>27.15f}{valor_math:>27.15f}{erro:>12.2e}")


# Compara todas as funções para um valor de x e N termos.
def mostrar_comparacao(x, termos):
    print(f"\nx = {x}, N = {termos}")
    print(f"{'':<6}{'MyMath':>27}{'math':>27}{'Erro':>12}")
    comparar("sin", mymath.seno(x, termos), math.sin(x))
    comparar("cos", mymath.cosseno(x, termos), math.cos(x))
    comparar("tan", mymath.tangente(x, termos), math.tan(x))
    # A math não tem cot, por isso usa-se 1 / tan. Em x = 0 não existe.
    if x != 0:
        comparar("cot", mymath.cotangente(x, termos), 1 / math.tan(x))
    comparar("exp", mymath.exponencial(x, termos), math.exp(x))
    # A raiz quadrada só existe para números positivos.
    if x >= 0:
        comparar("sqrt", mymath.raiz_quadrada(x), math.sqrt(x))


# Pede x e N até o utilizador não querer continuar.
def main():
    continuar = "s"
    while continuar == "s":
        x = float(input("\nValor de x (em radianos): "))
        termos = int(input("Número de termos N: "))
        mostrar_comparacao(x, termos)
        continuar = input("\nCalcular outro valor? (s/n): ")


if __name__ == "__main__":
    main()