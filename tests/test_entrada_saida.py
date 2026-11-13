# Testes da leitura da entrada e da formatacao da saida
import unittest

from entrada_saida import ler_processos, formatar_linha, formatar_numero


class TestLerProcessos(unittest.TestCase):

    def test_exemplo_do_enunciado(self):
        texto = "0 20\n0 10\n4 6\n4 8\n"
        self.assertEqual(ler_processos(texto), [(0, 20), (0, 10), (4, 6), (4, 8)])

    def test_sem_quebra_de_linha_no_final(self):
        self.assertEqual(ler_processos("0 10\n4 4"), [(0, 10), (4, 4)])

    def test_linhas_em_branco_no_meio_e_no_fim(self):
        texto = "0 10\n\n4 4\n\n\n"
        self.assertEqual(ler_processos(texto), [(0, 10), (4, 4)])

    def test_espacos_sobrando(self):
        texto = "  0   10  \n4 4   \n"
        self.assertEqual(ler_processos(texto), [(0, 10), (4, 4)])

    def test_arquivo_do_windows(self):
        # no windows a quebra de linha e \r\n
        texto = "0 10\r\n4 4\r\n"
        self.assertEqual(ler_processos(texto), [(0, 10), (4, 4)])

    def test_mantem_a_ordem_do_arquivo(self):
        # quem ordena e o algoritmo, a leitura nao mexe na ordem
        self.assertEqual(ler_processos("5 3\n0 2\n"), [(5, 3), (0, 2)])

    def test_um_unico_processo(self):
        self.assertEqual(ler_processos("3 4\n"), [(3, 4)])

    def test_entrada_vazia(self):
        self.assertEqual(ler_processos(""), [])

    def test_arquivo_com_bom_do_bloco_de_notas(self):
        texto = "\ufeff0 20\n0 10\n"
        self.assertEqual(ler_processos(texto), [(0, 20), (0, 10)])

    def test_todos_os_pares_na_mesma_linha(self):
        texto = "0 20 0 10 4 6 4 8\n"
        self.assertEqual(ler_processos(texto), [(0, 20), (0, 10), (4, 6), (4, 8)])

    def test_separado_por_tab(self):
        self.assertEqual(ler_processos("0\t20\n4\t6\n"), [(0, 20), (4, 6)])


class TestFormatarSaida(unittest.TestCase):

    def test_linha_do_enunciado(self):
        self.assertEqual(formatar_linha("RR", 31.5, 2.0, 20.5), "RR 31,5 2,0 20,5")

    def test_numero_inteiro_ganha_casa_decimal(self):
        self.assertEqual(formatar_linha("FCFS", 10, 3, 3), "FCFS 10,0 3,0 3,0")

    def test_usa_virgula_e_nao_ponto(self):
        self.assertNotIn(".", formatar_linha("SJF", 21.5, 10.5, 10.5))

    def test_arredonda_cinco_pra_cima(self):
        # o round() do python daria 2,2 aqui
        self.assertEqual(formatar_numero(2.25), "2,3")
        self.assertEqual(formatar_numero(2.75), "2,8")
        self.assertEqual(formatar_numero(0.05), "0,1")

    def test_dizima(self):
        self.assertEqual(formatar_numero(8 / 3), "2,7")
        self.assertEqual(formatar_numero(2 / 3), "0,7")
        self.assertEqual(formatar_numero(13 / 3), "4,3")

    def test_zero(self):
        self.assertEqual(formatar_numero(0), "0,0")

    def test_sem_espaco_no_fim_e_um_espaco_entre_os_valores(self):
        linha = formatar_linha("RR", 11.0, 0.5, 4.0)
        self.assertEqual(linha, linha.strip())
        self.assertEqual(linha.split(" "), ["RR", "11,0", "0,5", "4,0"])


if __name__ == "__main__":
    unittest.main()
