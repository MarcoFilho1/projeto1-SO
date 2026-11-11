# Algoritmos de escalonamento: FCFS, SJF e RR
#
# Todos recebem a lista de processos no formato (chegada, duracao), na ordem do arquivo,
# e devolvem uma lista com (inicio_primeira_execucao, fim) de cada processo, na mesma ordem.


# Atende na ordem de chegada. Se dois chegam juntos, vai quem aparece primeiro no arquivo
def fcfs(processos):
    resultado = [None] * len(processos)
    # sorted e estavel, entao em caso de empate a ordem do arquivo e mantida
    ordem = sorted(range(len(processos)), key=lambda i: processos[i][0])

    tempo = 0
    for i in ordem:
        chegada, duracao = processos[i]
        # se a cpu ficou livre e ninguem chegou ainda, pula pro tempo da chegada
        if tempo < chegada:
            tempo = chegada
        inicio = tempo
        tempo += duracao
        resultado[i] = (inicio, tempo)

    return resultado


def sjf(processos):
    raise NotImplementedError


def rr(processos, quantum=2):
    raise NotImplementedError
