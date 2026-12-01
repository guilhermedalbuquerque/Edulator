"""
UTILS / ARQUIVO

Funções de leitura e gravação dos arquivos .txt da pasta "database".
Os três CRUDs (escola, professor e aluno) usam estas mesmas funções.


Formato dos arquivos: um registro por linha, campos separados por ";"
Exemplo: 1;Escola Horizonte;contato@escolahorizonte.edu.br;26123456
"""

import os

# Caminho da pasta "database", calculado a partir deste arquivo.
# Assim o programa encontra os dados mesmo se for executado de outra pasta no VS Code.
PASTA_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_DATABASE = os.path.join(PASTA_PROJETO, "database")


def caminho(nome_arquivo):
    """Monta o caminho completo de um arquivo dentro de database/."""
    return os.path.join(PASTA_DATABASE, nome_arquivo)


def ler_linhas(nome_arquivo):
    """
   
    Cada linha do arquivo vira uma lista com os campos, por exemplo:
    "1;Ana;13"  ->  ["1", "Ana", "13"]
    """
    linhas = []

    try:
        with open(caminho(nome_arquivo), "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha != "":
                    linhas.append(linha.split(";"))

    # EXCEÇÃO: se o arquivo ainda não existe, só devolve a lista vazia.
    except FileNotFoundError:
        pass

    return linhas


def gravar_linhas(nome_arquivo, registros):
    """
    Reescreve o arquivo inteiro com os registros recebidos.
    "registros" é uma lista de TUPLAS, uma tupla por linha.
    """
    os.makedirs(PASTA_DATABASE, exist_ok=True)

    with open(caminho(nome_arquivo), "w", encoding="utf-8") as arquivo:
        for campos in registros:
            linha = ";".join(str(campo) for campo in campos)
            arquivo.write(linha + "\n")


def proximo_codigo(lista, chave="codigo"):
    """
    Gera o próximo código automático (maior código + 1).
    Funciona para qualquer lista de dicionários (escolas, professores, alunos).
    """
    maior = 0
    for item in lista:
        if item[chave] > maior:
            maior = item[chave]
    return maior + 1
