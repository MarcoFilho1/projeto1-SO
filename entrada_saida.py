from decimal import Decimal, ROUND_HALF_UP


# Le o texto da entrada e devolve a lista de processos como (chegada, duracao)
def ler_processos(texto):
    # o bloco de notas do windows as vezes coloca um caractere invisivel (BOM) no inicio
    texto = texto.replace("\ufeff", "")
    # le todos os numeros de uma vez, assim funciona com um par por linha ou tudo numa linha so
    numeros = [int(x) for x in texto.split()]

    processos = []
    # os numeros vem em pares: chegada e duracao
    for i in range(0, len(numeros) - 1, 2):
        processos.append((numeros[i], numeros[i + 1]))
    return processos


# Arredonda pra uma casa decimal e troca o ponto por virgula, ex: 2.25 vira "2,3"
def formatar_numero(valor):
    # o round() do python arredonda 2.25 pra 2.2, por isso usei Decimal com ROUND_HALF_UP
    arredondado = Decimal(str(valor)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return str(arredondado).replace(".", ",")


# Monta a linha de saida, ex: "RR 31,5 2,0 20,5"
def formatar_linha(sigla, retorno, resposta, espera):
    numeros = [formatar_numero(v) for v in (retorno, resposta, espera)]
    return sigla + " " + " ".join(numeros)
