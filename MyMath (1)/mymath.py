# Biblioteca MyMath: raiz quadrada, sin, cos, tan, cot e exp.
PI = 3.141592653589793


# Metódo da Babilónia (Heron): média entre a estemativa e numero / estemativa.
def raiz_quadrada(numero):
    if numero == 0:
        return 0.0
    estemativa = numero
    nova = (estemativa + numero / estemativa) / 2
    while abs(nova - estemativa) > 1e-15 * nova:
        estemativa = nova
        nova = (estemativa + numero / estemativa) / 2
    return nova


# Tira as voltas completas (2 * PI) para angulo ficar entre -PI e PI.
# Perto de zero a série precisa de menos termos.
def reduzir_angulo(x):
    voltas = round(x / (2 * PI))
    return x - voltas * 2 * PI


# Taylor do seno: sin(x) = x - x^3/3! + x^5/5! - ...  (N termos)
def seno(x, termos):
    x = reduzir_angulo(x)
    termo = x
    soma = 0
    for n in range(termos):
        soma = soma + termo
        # O termo seguinte calcula-se a partir do atual.
        termo = -termo * x * x / ((2 * n + 2) * (2 * n + 3))
    return soma

# Taylor do cosseno: cos(x) = 1 - x^2/2! + x^4/4! - ...  (N termos)
def cosseno(x, termos):
    x = reduzir_angulo(x)
    termo = 1
    soma = 0
    for n in range(termos):
        soma = soma + termo
        termo = -termo * x * x / ((2 * n + 1) * (2 * n + 2))
    return soma

# tan(x) = sin(x) / cos(x)
def tangente(x, termos):
    return seno(x, termos) / cosseno(x, termos)


# cot(x) = cos(x) / sin(x)
def cotangente(x, termos):
    return cosseno(x, termos) / seno(x, termos)


# Taylor do exp: e^x = 1 + x + x^2/2! + x^3/3! + ...  (N termos)
def exponencial(x, termos):
    termo = 1
    soma = 0
    for n in range(termos):
        soma = soma + termo
        termo = termo * x / (n + 1)
    return soma