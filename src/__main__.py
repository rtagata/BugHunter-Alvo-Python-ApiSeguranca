"""Demonstração do alvo Python de API e segurança.

Chama alguns endpoints simulados com dados fictícios e imprime as
respostas para conferência visual rápida.
"""

from api import criar_pedido, listar_usuarios_admin, processar_pagamento


def main():
    print(listar_usuarios_admin(None))
    print(criar_pedido("teclado", 2))
    print(processar_pagamento(100.0))


if __name__ == "__main__":
    main()
