# Algoritmos de escalonamento: FCFS, SJF e RR
#
# Todos recebem a lista de processos no formato (chegada, duracao), na ordem do arquivo,
# e devolvem uma lista com (inicio_primeira_execucao, fim) de cada processo, na mesma ordem.

from collections import deque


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


# Round Robin: cada processo roda no maximo `quantum` unidades e volta pro fim da fila
def rr(processos, quantum=2):
    n = len(processos)
    restante = [duracao for chegada, duracao in processos]
    inicio = [None] * n
    fim = [None] * n

    ordem = sorted(range(n), key=lambda i: processos[i][0])
    proximo = 0  # posicao em `ordem` do proximo processo que ainda nao chegou
    fila = deque()
    tempo = 0

    while proximo < n or fila:
        # coloca na fila todo mundo que ja chegou ate o tempo atual
        while proximo < n and processos[ordem[proximo]][0] <= tempo:
            fila.append(ordem[proximo])
            proximo += 1

        # fila vazia: cpu fica parada ate o proximo processo chegar
        if not fila:
            tempo = processos[ordem[proximo]][0]
            continue

        atual = fila.popleft()
        if inicio[atual] is None:
            inicio[atual] = tempo

        executa = min(quantum, restante[atual])
        tempo += executa
        restante[atual] -= executa

        # quem chegou durante esse quantum entra na fila antes do processo que foi interrompido
        # (e assim que os exemplos do enunciado batem)
        while proximo < n and processos[ordem[proximo]][0] <= tempo:
            fila.append(ordem[proximo])
            proximo += 1

        if restante[atual] > 0:
            fila.append(atual)
        else:
            fim[atual] = tempo

    return list(zip(inicio, fim))
