# Roda o programa de verdade, como o corretor automatico faria,
# e compara a saida byte a byte com os arquivos casos/N.out
import subprocess
import sys
import unittest
from pathlib import Path

PASTA_PROJETO = Path(__file__).resolve().parent.parent
PROGRAMA = PASTA_PROJETO / "escalonador.py"
PASTA_CASOS = PASTA_PROJETO / "casos"


# Roda o escalonador com os argumentos dados e devolve o que ele imprimiu
def rodar(argumentos, entrada=None):
    processo = subprocess.run(
        [sys.executable, str(PROGRAMA)] + argumentos,
        input=entrada,
        capture_output=True,
        timeout=10,
    )
    return processo


class TestPontaAPonta(unittest.TestCase):

    def test_todos_os_casos(self):
        casos = sorted(PASTA_CASOS.glob("*.in"))
        self.assertTrue(casos, "nenhum caso encontrado em casos/")

        for arquivo_entrada in casos:
            arquivo_saida = arquivo_entrada.with_suffix(".out")
            with self.subTest(caso=arquivo_entrada.name):
                processo = rodar([str(arquivo_entrada)])
                self.assertEqual(processo.returncode, 0, processo.stderr.decode())
                self.assertEqual(processo.stderr, b"")
                self.assertEqual(processo.stdout, arquivo_saida.read_bytes())

    def test_lendo_pelo_terminal(self):
        # mesma coisa, mas mandando a entrada pelo stdin em vez do caminho do arquivo
        entrada = (PASTA_CASOS / "1.in").read_bytes()
        processo = rodar([], entrada=entrada)
        self.assertEqual(processo.returncode, 0, processo.stderr.decode())
        self.assertEqual(processo.stdout, (PASTA_CASOS / "1.out").read_bytes())


if __name__ == "__main__":
    unittest.main()
