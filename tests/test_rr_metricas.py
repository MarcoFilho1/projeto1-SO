# Testes do RR e do calculo das metricas.
# Os resultados esperados foram calculados a mao a partir do enunciado.
import unittest

from algoritmos import rr
from metricas import metricas


class TestRR(unittest.TestCase):

    def test_exemplo_enunciado(self):
        processos = [(0, 20), (0, 10), (4, 6), (4, 8)]
        # quantum = 2, entao todos se revezam ate terminar
        esperado = [(0, 44), (2, 34), (6, 24), (8, 32)]
        self.assertEqual(rr(processos), esperado)

    def test_caso_teste_1(self):
        processos = [(0, 10), (4, 4), (8, 6), (21, 8)]
        # P3 chega em 21 com a cpu livre desde 20
        esperado = [(0, 18), (4, 10), (10, 20), (21, 29)]
        self.assertEqual(rr(processos), esperado)

    def test_caso_teste_2(self):
        processos = [(0, 10), (0, 4), (0, 6), (0, 8)]
        # todos chegam juntos, entao rodam na ordem do arquivo, um quantum por vez
        esperado = [(0, 28), (2, 12), (4, 20), (6, 26)]
        self.assertEqual(rr(processos), esperado)

    def test_processo_termina_antes_do_quantum(self):
        # o P0 tem duracao 1, entao termina antes dos 2 do quantum e passa a vez
        processos = [(0, 1), (0, 5)]
        esperado = [(0, 1), (1, 6)]
        self.assertEqual(rr(processos), esperado)

    def test_duracao_multipla_do_quantum(self):
        # duracoes 4 e 2: cada processo usa quantums inteiros e sai da fila ao zerar
        processos = [(0, 4), (0, 2)]
        esperado = [(0, 6), (2, 4)]
        self.assertEqual(rr(processos), esperado)

    def test_duracao_nao_multipla_do_quantum(self):
        # duracao 5: o ultimo quantum e parcial (1 unidade) e o processo termina antes
        processos = [(0, 5), (0, 2)]
        esperado = [(0, 7), (2, 4)]
        self.assertEqual(rr(processos), esperado)

    def test_chegada_no_fim_do_quantum(self):
        # P1 chega exatamente em t=2, quando o quantum de P0 termina:
        # pela regra de desempate, quem chegou entra na fila antes do processo interrompido
        processos = [(0, 4), (2, 2)]
        esperado = [(0, 6), (2, 4)]
        self.assertEqual(rr(processos), esperado)

    def test_cpu_ociosa_com_fila_vazia(self):
        # P0 termina em 2 e a fila fica vazia ate P1 chegar em 5
        processos = [(0, 2), (5, 2)]
        esperado = [(0, 2), (5, 7)]
        self.assertEqual(rr(processos), esperado)

    def test_um_unico_processo_longo(self):
        # um processo de duracao 7 precisa de varios quantums ate terminar
        processos = [(0, 7)]
        esperado = [(0, 7)]
        self.assertEqual(rr(processos), esperado)


class TestMetricas(unittest.TestCase):

    def test_exemplo_enunciado(self):
        processos = [(0, 20), (0, 10), (4, 6), (4, 8)]
        resultado = [(0, 44), (2, 34), (6, 24), (8, 32)]
        # retorno: 44, 34, 20 e 28; resposta: 0, 2, 2 e 4; espera: 24, 24, 14 e 20
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 31.5)
        self.assertAlmostEqual(resposta, 2.0)
        self.assertAlmostEqual(espera, 20.5)

    def test_caso_teste_1(self):
        processos = [(0, 10), (4, 4), (8, 6), (21, 8)]
        resultado = [(0, 18), (4, 10), (10, 20), (21, 29)]
        # retorno: 18, 6, 12 e 8; resposta: 0, 0, 2 e 0; espera: 8, 2, 6 e 0
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 11.0)
        self.assertAlmostEqual(resposta, 0.5)
        self.assertAlmostEqual(espera, 4.0)

    def test_caso_teste_2(self):
        processos = [(0, 10), (0, 4), (0, 6), (0, 8)]
        resultado = [(0, 28), (2, 12), (4, 20), (6, 26)]
        # retorno: 28, 12, 20 e 26; resposta: 0, 2, 4 e 6; espera: 18, 8, 14 e 18
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 21.5)
        self.assertAlmostEqual(resposta, 3.0)
        self.assertAlmostEqual(espera, 14.5)


if __name__ == "__main__":
    unittest.main()
