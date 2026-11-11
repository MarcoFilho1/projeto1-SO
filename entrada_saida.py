from decimal import Decimal, ROUND_HALF_UP


# Le o texto da entrada e devolve a lista de processos como (chegada, duracao)
def ler_processos(texto):
    processos = []
    for linha in texto.splitlines():
        partes = linha.split()
        # pula linha em branco (ex: quebra de linha sobrando no fim do arquivo)
        if not partes:
            continue
        chegada, duracao = int(partes[0]), int(partes[1])
        processos.append((chegada, duracao))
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
