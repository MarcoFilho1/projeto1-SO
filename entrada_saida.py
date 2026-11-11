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


# Monta a linha de saida, ex: "RR 31,5 2,0 20,5"
def formatar_linha(sigla, retorno, resposta, espera):
    raise NotImplementedError
