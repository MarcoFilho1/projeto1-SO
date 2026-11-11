# Recebe os processos (chegada, duracao) e o resultado de um algoritmo (inicio, fim)
# e devolve a media do tempo de retorno, de resposta e de espera, nessa ordem.
#   retorno = fim - chegada
#   resposta = inicio - chegada
#   espera = retorno - duracao
def metricas(processos, resultado):
    raise NotImplementedError
