# projeto1-SO

Projeto de Algoritmos de Escalonamento da disciplina de Sistemas Operacionais (UFPB, 2026.2).

O programa le uma lista de processos (tempo de chegada e duracao) e imprime o tempo medio de retorno, resposta e espera para os algoritmos FCFS, SJF e RR (quantum = 2).

## Como rodar

Precisa de Python 3.8 ou mais novo. Nao usa nenhuma biblioteca externa.

```
python3 main.py entrada.txt
```

Tambem da pra mandar a entrada pelo terminal:

```
python3 main.py < entrada.txt
```

## Testes

```
python3 -m unittest
```

## Organizacao

- `main.py`: programa principal (le a entrada, roda os algoritmos e imprime a saida)
- `algoritmos.py`: FCFS, SJF e RR
- `metricas.py`: calculo das medias
- `tests/`: testes
- `casos/`: entradas e saidas esperadas usadas no teste de ponta a ponta

## Combinado entre as funcoes

- Um processo e a tupla `(chegada, duracao)`, e a lista fica na ordem do arquivo
- Cada algoritmo devolve, na mesma ordem da entrada, `(inicio_primeira_execucao, fim)` de cada processo
- `metricas(processos, resultado)` devolve `(retorno, resposta, espera)` medios

## Dupla

- Marco Filho
- Eliabe Rodrigues
