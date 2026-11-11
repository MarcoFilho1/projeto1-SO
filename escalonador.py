# Programa principal: le a entrada, roda os tres algoritmos e imprime as metricas
import sys

from algoritmos import fcfs, sjf, rr
from entrada_saida import ler_processos, formatar_linha
from metricas import metricas


def main():
    # le do arquivo passado como argumento, ou do terminal se nao passar nada
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as arquivo:
            texto = arquivo.read()
    else:
        texto = sys.stdin.read()

    processos = ler_processos(texto)

    for sigla, algoritmo in [("FCFS", fcfs), ("SJF", sjf), ("RR", rr)]:
        resultado = algoritmo(processos)
        retorno, resposta, espera = metricas(processos, resultado)
        print(formatar_linha(sigla, retorno, resposta, espera))


if __name__ == "__main__":
    main()
