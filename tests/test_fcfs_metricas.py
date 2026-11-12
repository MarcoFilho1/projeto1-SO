# Testes do FCFS e do calculo das metricas.
# Os resultados esperados foram calculados a mao a partir do enunciado.
import unittest

from algoritmos import fcfs
from metricas import metricas


class TestFCFS(unittest.TestCase):
    def test_exemplo_enunciado(self):
        processos = [(0, 20), (0, 10), (4, 6), (4, 8)]
        # todos na ordem de chegada (empate fica pela ordem do arquivo)
        esperado = [(0, 20), (20, 30), (30, 36), (36, 44)]
        self.assertEqual(fcfs(processos), esperado)

    def test_caso_teste_1(self):
        processos = [(0, 10), (4, 4), (8, 6), (21, 8)]
        # P3 chega em 21 com a cpu livre desde 20
        esperado = [(0, 10), (10, 14), (14, 20), (21, 29)]
        self.assertEqual(fcfs(processos), esperado)

    def test_caso_teste_2(self):
        processos = [(0, 10), (0, 4), (0, 6), (0, 8)]
        # todos chegam juntos, entao vai pela ordem do arquivo
        esperado = [(0, 10), (10, 14), (14, 20), (20, 28)]
        self.assertEqual(fcfs(processos), esperado)

    def test_um_unico_processo(self):
        # a cpu fica parada ate o processo chegar
        processos = [(3, 4)]
        esperado = [(3, 7)]
        self.assertEqual(fcfs(processos), esperado)

    def test_cpu_ociosa_entre_chegadas(self):
        # a cpu termina em 10 e fica parada ate o processo chegar em 21
        processos = [(0, 10), (21, 8)]
        esperado = [(0, 10), (21, 29)]
        self.assertEqual(fcfs(processos), esperado)

    def test_entrada_fora_de_ordem_de_chegada(self):
        # o primeiro do arquivo chega depois, entao o FCFS atende pela ordem de chegada
        processos = [(4, 2), (0, 3), (2, 1)]
        esperado = [(4, 6), (0, 3), (3, 4)]
        self.assertEqual(fcfs(processos), esperado)

    def test_empate_na_chegada(self):
        # os dois chegam juntos em 2, entao vai quem aparece primeiro no arquivo
        processos = [(2, 4), (2, 2)]
        esperado = [(2, 6), (6, 8)]
        self.assertEqual(fcfs(processos), esperado)


class TestMetricas(unittest.TestCase):
    def test_exemplo_enunciado(self):
        processos = [(0, 20), (0, 10), (4, 6), (4, 8)]
        resultado = [(0, 20), (20, 30), (30, 36), (36, 44)]
        # retorno: 20, 30, 32 e 40; resposta e espera: 0, 20, 26 e 32
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 30.5)
        self.assertAlmostEqual(resposta, 19.5)
        self.assertAlmostEqual(espera, 19.5)

    def test_caso_teste_1(self):
        processos = [(0, 10), (4, 4), (8, 6), (21, 8)]
        resultado = [(0, 10), (10, 14), (14, 20), (21, 29)]
        # retorno: 10, 10, 12 e 8; resposta e espera: 0, 6, 6 e 0
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 10.0)
        self.assertAlmostEqual(resposta, 3.0)
        self.assertAlmostEqual(espera, 3.0)

    def test_caso_teste_2(self):
        processos = [(0, 10), (0, 4), (0, 6), (0, 8)]
        resultado = [(0, 10), (10, 14), (14, 20), (20, 28)]
        # retorno: 10, 14, 20 e 28; resposta e espera: 0, 10, 14 e 20
        retorno, resposta, espera = metricas(processos, resultado)
        self.assertAlmostEqual(retorno, 18.0)
        self.assertAlmostEqual(resposta, 11.0)
        self.assertAlmostEqual(espera, 11.0)


if __name__ == "__main__":
    unittest.main()
