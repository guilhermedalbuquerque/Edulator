"""
CONTROLLER / PROFESSOR  —  CRUD 2 de 3
--------------------------------------
Cada professor é um DICIONÁRIO:
    {"codigo": 1, "nome": "...", "email": "...", "disciplina": "...", "codigo_escola": 1}
Salvo em database/professores.txt
Linha do arquivo: codigo;nome;email;disciplina;codigo_escola
"""

from utils.arquivo import ler_linhas, gravar_linhas, proximo_codigo
from utils.validacoes import (ler_nome, ler_email, ler_texto, ler_inteiro,
                              ler_atualizacao, validar_nome, validar_email, confirmar)
from controllers.escola_controller import escolher_escola, nome_da_escola

ARQUIVO = "professores.txt"


# ---------- Funções de apoio ----------

def carregar_professores():
    professores = []

    for dados in ler_linhas(ARQUIVO):
        try:
            professor = {
                "codigo": int(dados[0]),
                "nome": dados[1],
                "email": dados[2],
                "disciplina": dados[3],
                "codigo_escola": int(dados[4]),
            }
            professores.append(professor)

        except (IndexError, ValueError):
            print("Aviso: uma linha inválida de professores.txt foi ignorada.")

    return professores


def salvar_professores(professores):
    registros = []
    for p in professores:
        registros.append((p["codigo"], p["nome"], p["email"], p["disciplina"], p["codigo_escola"]))
    gravar_linhas(ARQUIVO, registros)


def buscar_professor(codigo):
    for professor in carregar_professores():
        if professor["codigo"] == codigo:
            return professor
    return None


# ---------- CRUD ----------

def cadastrar_professor():
    """CREATE — o professor precisa estar vinculado a uma escola existente."""
    print("\n--- Cadastrar professor ---")

    codigo_escola = escolher_escola()
    if codigo_escola is None:
        return

    professores = carregar_professores()

    professor = {
        "codigo": proximo_codigo(professores),
        "nome": ler_nome("Nome do professor: "),
        "email": ler_email("E-mail institucional: "),
        "disciplina": ler_texto("Disciplina: "),
        "codigo_escola": codigo_escola,
    }

    professores.append(professor)
    salvar_professores(professores)
    print(f"Professor cadastrado! Código de acesso: {professor['codigo']}")


def listar_professores():
    """READ"""
    professores = carregar_professores()

    if len(professores) == 0:
        print("Nenhum professor cadastrado.")
        return

    print("\n--- Professores cadastrados ---")
    for p in professores:
        print(f"[{p['codigo']}] {p['nome']} | {p['disciplina']} | "
              f"{nome_da_escola(p['codigo_escola'])} | {p['email']}")


def atualizar_professor():
    """UPDATE"""
    professores = carregar_professores()
    codigo = ler_inteiro("Código do professor que deseja atualizar: ")

    for p in professores:
        if p["codigo"] == codigo:
            print("Pressione Enter para manter o valor atual.")
            p["nome"] = ler_atualizacao("Nome", p["nome"], validar_nome)
            p["email"] = ler_atualizacao("E-mail", p["email"], validar_email)
            p["disciplina"] = ler_atualizacao("Disciplina", p["disciplina"])

            if confirmar("Deseja trocar a escola do professor?"):
                nova_escola = escolher_escola()
                if nova_escola is not None:
                    p["codigo_escola"] = nova_escola

            salvar_professores(professores)
            print("Professor atualizado!")
            return

    print("Professor não encontrado.")


def remover_professor():
    """DELETE"""
    professores = carregar_professores()
    codigo = ler_inteiro("Código do professor que deseja remover: ")

    for p in professores:
        if p["codigo"] == codigo:
            if confirmar(f"Remover {p['nome']}?"):
                professores.remove(p)
                salvar_professores(professores)
                print("Professor removido.")
            return

    print("Professor não encontrado.")
