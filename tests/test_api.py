"""Testes do caminho feliz do alvo Python de API e segurança.

Conferem login válido e criação de pedido. Casos de abuso ficam
fora de propósito, para não entregar o gabarito dos problemas
plantados neste projeto-alvo.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from api import criar_pedido, login


class TestApi(unittest.TestCase):
    """Agrupa os testes básicos dos endpoints simulados."""

    def test_login_valido(self):
        self.assertTrue(login("ana", "senha-fake-ana"))

    def test_login_invalido(self):
        self.assertFalse(login("ana", "errada"))

    def test_criar_pedido(self):
        self.assertIn("mouse", criar_pedido("mouse", 1))


if __name__ == "__main__":
    unittest.main()
