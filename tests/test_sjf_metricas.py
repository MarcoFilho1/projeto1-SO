# Testes do SJF e do calculo das metricas.
# Os resultados esperados foram calculados a mao a partir do enunciado.
import unittest

from algoritmos import sjf
from metricas import metricas


class TestSJF(unittest.TestCase):

    def test_exemplo_do_enunciado(self):
        processos = [(0, 20), (0, 10), (4, 6), (4, 8)]
        # P1 0-10, depois P2 10-16, P3 16-24 e por ultimo o maior, P0 24-44
        esperado = [(24, 44), (0, 10), (10, 16), (16, 24)]
        self.assertEqual(sjf(processos), esperado)

    def test_caso_de_teste_1(self):
        processos = [(0, 10), (4, 4), (8, 6), (21, 8)]
        # P3 chega em 21 com a cpu livre desde 20
        esperado = [(0, 10), (10, 14), (14, 20), (21, 29)]
        self.assertEqual(sjf(processos), esperado)

    def test_caso_de_teste_2(self):
        processos = [(0, 10), (0, 4), (0, 6), (0, 8)]
        # todos chegam juntos, entao vai do menor pro maior
        esperado = [(18, 28), (0, 4), (4, 10), (10, 18)]
        self.assertEqual(sjf(processos), esperado)

    def test_processo_curto_nao_interrompe_o_que_esta_rodando(self):
        # o segundo chega em 1 e e bem menor, mas o SJF nao e preemptivo
        processos = [(0, 10), (1, 2)]
        self.assertEqual(sjf(processos), [(0, 10), (10, 12)])

    def test_empate_na_duracao_vai_quem_chegou_primeiro(self):
        # em 5 os dois de duracao 3 estao esperando, o que chegou em 1 vai antes do que chegou em 2
        processos = [(0, 5), (2, 3), (1, 3)]
        self.assertEqual(sjf(processos), [(0, 5), (8, 11), (5, 8)])

    def test_empate_total_vai_pela_ordem_do_arquivo(self):
        processos = [(0, 3), (0, 3)]
        self.assertEqual(sjf(processos), [(0, 3), (3, 6)])

    def test_cpu_ociosa_e_entrada_fora_de_ordem(self):
        # o primeiro do arquivo chega depois, e entre 2 e 5 a cpu fica parada
        processos = [(5, 3), (0, 2)]
        self.assertEqual(sjf(processos), [(5, 8), (0, 2)])

    def test_um_unico_processo(self):
        self.assertEqual(sjf([(3, 4)]), [(3, 7)])

    def test_resultado_tem_a_mesma_ordem_da_entrada(self):
        processos = [(0, 9), (0, 1), (0, 5)]
        resultado = sjf(processos)
        self.assertEqual(len(resultado), 3)
        # cada processo roda exatamente a sua duracao
        for (chegada, duracao), (inicio, fim) in zip(processos, resultado):
            self.assertEqual(fim - inicio, duracao)


class TestMetricas(unittest.TestCase):

    def test_dois_processos_simples(self):
        processos = [(0, 4), (1, 3)]
        resultado = [(0, 4), (4, 7)]
        # retorno: 4 e 6, resposta: 0 e 3, espera: 0 e 3
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 5.0)
        self.assertAlmostEqual(resposta, 1.5)
        self.assertAlmostEqual(espera, 1.5)

    def test_resposta_menor_que_espera_quando_processo_e_interrompido(self):
        # resultado de um round robin: P0 roda 0-2, P1 2-4, P0 volta e termina em 5
        processos = [(0, 3), (2, 2)]
        resultado = [(0, 5), (2, 4)]
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 3.5)
        self.assertAlmostEqual(resposta, 0.0)
        self.assertAlmostEqual(espera, 1.0)

    def test_exemplo_do_enunciado_com_fcfs(self):
        processos = [(0, 20), (0, 10), (4, 6), (4, 8)]
        resultado = [(0, 20), (20, 30), (30, 36), (36, 44)]
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 30.5)
        self.assertAlmostEqual(resposta, 19.5)
        self.assertAlmostEqual(espera, 19.5)

    def test_media_que_nao_e_exata(self):
        processos = [(0, 1), (0, 1), (0, 1)]
        resultado = [(0, 1), (1, 2), (2, 3)]
        # retorno 1+2+3 = 6, media 2; resposta 0+1+2 = 3, media 1
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 2.0)
        self.assertAlmostEqual(resposta, 1.0)
        self.assertAlmostEqual(espera, 1.0)

        processos = [(0, 2), (0, 1), (1, 1)]
        resultado = [(0, 2), (2, 3), (3, 4)]
        # retorno 2+3+3 = 8, media 2,666...
        retorno, _, _ = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 8 / 3)

    def test_no_sjf_resposta_e_igual_a_espera(self):
        # sem interrupcao, o tempo ate comecar e o mesmo tempo que ficou esperando
        processos = [(0, 10), (4, 4), (8, 6), (21, 8)]
        _, resposta, espera = metricas(processos, sjf(processos))
        self.assertAlmostEqual(resposta, espera)


if __name__ == "__main__":
    unittest.main()
