# Recebe os processos (chegada, duracao) e o resultado de um algoritmo (inicio, fim)
# e devolve a media do tempo de retorno, de resposta e de espera, nessa ordem.
#   retorno = fim - chegada
#   resposta = inicio - chegada
#   espera = retorno - duracao
def metricas(processos, resultado):
    n = len(processos)
    if n == 0:
        return (0.0, 0.0, 0.0)

    retorno = 0
    resposta = 0
    espera = 0

    for (chegada, duracao), (inicio, fim) in zip(processos, resultado):
        retorno += fim - chegada
        resposta += inicio - chegada
        espera += (fim - chegada) - duracao

    return (retorno / n, resposta / n, espera / n)
