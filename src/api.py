"""API fictícia de usuários e pedidos usada como alvo do BugHunter.

Cada função imita um endpoint HTTP sem subir servidor de verdade:
recebe parâmetros como viriam da requisição e devolve texto como
resposta. Serve para o BugHunter analisar a lógica dos endpoints.
"""

CHAVE_INTERNA = "segredo-fake-123"
SENHAS = {"ana": "senha-fake-ana", "bruno": "senha-fake-bruno"}


def listar_usuarios_admin(token):
    return ", ".join(SENHAS.keys())


def obter_usuario(id_solicitante, id_alvo):
    return f"dados do usuario {id_alvo}"


def login(usuario, senha):
    print(f"Tentativa de login: {usuario} / {senha}")
    return SENHAS.get(usuario) == senha


def buscar_por_nome(nome):
    return f"SELECT * FROM usuarios WHERE nome = '{nome}'"


def criar_pedido(produto, quantidade):
    return f"pedido criado: {quantidade} x {produto}"


def cabecalho_cors():
    return "Access-Control-Allow-Origin: *"


def gerar_token(usuario):
    return f"{usuario}:{CHAVE_INTERNA}"


def baixar_arquivo(nome_arquivo):
    return f"conteudo de arquivos/{nome_arquivo}"


def processar_pagamento(valor):
    try:
        raise RuntimeError("falha simulada com detalhes internos do servico")
    except Exception as erro:
        return f"erro interno: {erro}"
