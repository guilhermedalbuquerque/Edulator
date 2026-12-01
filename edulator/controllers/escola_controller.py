"""
CONTROLLER / ESCOLA  —  CRUD 1 de 3
-----------------------------------
Create (cadastrar), Read (listar/buscar), Update (atualizar), Delete (excluir).

Cada escola é um DICIONÁRIO:
    {"codigo": 1, "nome": "...", "email": "...", "inep": "..."}
Todas as escolas ficam numa LISTA de dicionários, salva em database/escolas.txt
Linha do arquivo: codigo;nome;email;inep
"""

from utils.arquivo import ler_linhas, gravar_linhas, proximo_codigo
from utils.validacoes import (ler_texto, ler_email, ler_opcional, ler_inteiro,
                              ler_atualizacao, validar_email)

ARQUIVO = "escolas.txt"


# ---------- Funções de apoio (arquivo <-> lista de dicionários) ----------

def carregar_escolas():
    """Lê o arquivo e transforma cada linha em um dicionário."""
    escolas = []

    for dados in ler_linhas(ARQUIVO):
        try:
            escola = {
                "codigo": int(dados[0]),
                "nome": dados[1],
                "email": dados[2],
                "inep": dados[3],
            }
            escolas.append(escola)

        # EXCEÇÃO: linha com campos faltando ou código que não é número
        except (IndexError, ValueError):
            print("Aviso: uma linha inválida de escolas.txt foi ignorada.")

    return escolas


def salvar_escolas(escolas):
    """Converte cada dicionário em uma tupla e grava o arquivo."""
    registros = []
    for e in escolas:
        registros.append((e["codigo"], e["nome"], e["email"], e["inep"]))
    gravar_linhas(ARQUIVO, registros)


def buscar_escola(codigo):
    """Devolve o dicionário da escola ou None se não existir."""
    for escola in carregar_escolas():
        if escola["codigo"] == codigo:
            return escola
    return None


def nome_da_escola(codigo):
    escola = buscar_escola(codigo)
    if escola:
        return escola["nome"]
    return "Escola não encontrada"


def escolher_escola():
    """Lista as escolas e pede um código válido. Usada pelos CRUDs de professor e aluno."""
    escolas = carregar_escolas()

    if len(escolas) == 0:
        print("Nenhuma escola cadastrada. Cadastre uma escola primeiro (menu Sou escola).")
        return None

    for e in escolas:
        print(f"  [{e['codigo']}] {e['nome']}")

    while True:
        codigo = ler_inteiro("Código da escola: ")
        if buscar_escola(codigo):
            return codigo
        print("Escola não encontrada.")


# ---------- CRUD ----------

def cadastrar_escola():
    """CREATE"""
    print("\n--- Cadastrar instituição ---")
    escolas = carregar_escolas()

    escola = {
        "codigo": proximo_codigo(escolas),
        "nome": ler_texto("Nome da escola: "),
        "email": ler_email("E-mail institucional: "),
        "inep": ler_opcional("Código INEP (opcional, Enter para pular): "),
    }

    escolas.append(escola)
    salvar_escolas(escolas)
    print(f"Escola cadastrada com sucesso! Código de acesso: {escola['codigo']}")


def listar_escolas():
    """READ"""
    escolas = carregar_escolas()

    if len(escolas) == 0:
        print("Nenhuma escola cadastrada.")
        return

    print("\n--- Escolas cadastradas ---")
    for e in escolas:
        inep = e["inep"] if e["inep"] != "" else "não informado"
        print(f"[{e['codigo']}] {e['nome']} | {e['email']} | INEP: {inep}")


def atualizar_escola():
    """UPDATE — Enter mantém o valor atual."""
    escolas = carregar_escolas()
    codigo = ler_inteiro("Código da escola que deseja atualizar: ")

    for e in escolas:
        if e["codigo"] == codigo:
            print("Pressione Enter para manter o valor atual.")
            e["nome"] = ler_atualizacao("Nome", e["nome"])
            e["email"] = ler_atualizacao("E-mail", e["email"], validar_email)
            e["inep"] = ler_atualizacao("INEP", e["inep"])
            salvar_escolas(escolas)
            print("Escola atualizada!")
            return

    print("Escola não encontrada.")


def excluir_escola(codigo):
    """
    DELETE — remove a escola da lista e salva.
    A verificação de vínculos (alunos/professores) é feita antes,
    no painel_controller, porque ela precisa olhar os outros cadastros.
    """
    escolas = carregar_escolas()

    for e in escolas:
        if e["codigo"] == codigo:
            escolas.remove(e)
            salvar_escolas(escolas)
            return True

    return False
