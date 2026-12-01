"""
CONTROLLER / PAINEL
-------------------
Funcionalidades que cruzam os três cadastros (escola + professor + aluno).
Ficam separadas para os controllers de CRUD não precisarem importar uns aos outros.

- Escola: alunos vinculados, avisos, declaração de conteúdos, remoção segura
- Professor: recomendar trilha, acompanhar alunos
"""

import os
from datetime import date

from utils.arquivo import PASTA_DATABASE
from utils.validacoes import ler_inteiro, confirmar
from controllers.escola_controller import buscar_escola, excluir_escola
from controllers.professor_controller import carregar_professores, buscar_professor
from controllers.aluno_controller import (carregar_alunos, salvar_alunos,
                                          escolher_trilha, resumo_aluno)
from models.trilha_model import (calcular_progresso, conteudos_concluidos,
                                 situacao_progresso)
from views.menu_view import exibir_cabecalho


def alunos_da_escola(codigo_escola):
    """LISTA com os alunos vinculados a uma escola."""
    vinculados = []
    for aluno in carregar_alunos():
        if aluno["codigo_escola"] == codigo_escola:
            vinculados.append(aluno)
    return vinculados


def pedir_escola():
    """Pede o código da escola (simula o login do Portal da Escola)."""
    escola = buscar_escola(ler_inteiro("Código da escola: "))
    if escola is None:
        print("Escola não encontrada.")
    return escola


# ---------- Funções da ESCOLA ----------

def ver_alunos_vinculados():
    escola = pedir_escola()
    if escola is None:
        return

    alunos = alunos_da_escola(escola["codigo"])
    exibir_cabecalho(f"Alunos vinculados • {escola['nome']}")

    if len(alunos) == 0:
        print("Nenhum aluno vinculado.")
        return

    # Indicadores do topo da home da escola
    ativos = 0
    for aluno in alunos:
        if aluno["trilha"] != "":
            ativos += 1
    print(f"Alunos: {len(alunos)}  |  Com trilha ativa: {round(ativos / len(alunos) * 100)}%\n")

    for aluno in alunos:
        print(resumo_aluno(aluno))


def ver_avisos():
    """Tela de notificações: classifica cada aluno pelo progresso."""
    escola = pedir_escola()
    if escola is None:
        return

    exibir_cabecalho(f"Avisos • {escola['nome']}")
    avisos = 0

    for aluno in alunos_da_escola(escola["codigo"]):
        progresso = calcular_progresso(aluno["trilha"], aluno["concluidos"])
        situacao = situacao_progresso(aluno["trilha"], progresso)

        if situacao == "EM ATENÇÃO":
            print(f"(!) Progresso em atenção: {aluno['nome']} está com {progresso}% em {aluno['trilha']}.")
            avisos += 1
        elif situacao == "META ALCANÇADA":
            print(f"(✓) Meta alcançada: {aluno['nome']} concluiu {aluno['trilha']}. Declaração disponível.")
            avisos += 1
        elif situacao == "SEM TRILHA":
            print(f"(i) {aluno['nome']} ainda não tem trilha recomendada.")
            avisos += 1

    if avisos == 0:
        print("Nenhum aviso no momento.")


def emitir_declaracao():
    """
    Fluxo do protótipo: perfil -> progresso -> revisar declaração -> confirmar -> documento.
    O documento é salvo como .txt em database/declaracoes/.
    """
    escola = pedir_escola()
    if escola is None:
        return

    matricula = ler_inteiro("Matrícula do aluno: ")
    aluno = None
    for a in alunos_da_escola(escola["codigo"]):
        if a["matricula"] == matricula:
            aluno = a

    if aluno is None:
        print("Aluno não encontrado nesta escola.")
        return

    conteudos = conteudos_concluidos(aluno["trilha"], aluno["concluidos"])
    if len(conteudos) == 0:
        print("O aluno ainda não concluiu nenhum conteúdo.")
        return

    # Monta o texto da declaração numa LISTA de linhas
    linhas = [
        "EDULATOR / REGISTRO DE APRENDIZAGEM",
        "-" * 40,
        f"Estudante: {aluno['nome']}",
        f"Escola: {escola['nome']}",
        f"Hospital: {aluno['hospital']}",
        f"Trilha: {aluno['trilha']}",
        f"Data de emissão: {date.today().strftime('%d/%m/%Y')}",
        "",
        "Conteúdos concluídos:",
    ]
    for conteudo in conteudos:
        linhas.append(f"  ✓ {conteudo}")
    linhas.append("")
    linhas.append("Documento ilustrativo, sem validade oficial.")

    exibir_cabecalho("Revise os dados antes de emitir")
    for linha in linhas:
        print(linha)

    if not confirmar("\nConfirmo que revisei os dados. Emitir documento?"):
        print("Emissão cancelada.")
        return

    pasta = os.path.join(PASTA_DATABASE, "declaracoes")
    nome_arquivo = os.path.join(pasta, f"declaracao_{aluno['matricula']}.txt")

    # EXCEÇÃO: protege contra erro de gravação (pasta sem permissão, disco cheio...)
    try:
        os.makedirs(pasta, exist_ok=True)
        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write("\n".join(linhas) + "\n")
        print(f"\nDocumento preparado! Salvo em: {nome_arquivo}")
    except OSError:
        print("Não foi possível salvar a declaração.")


def remover_escola_segura():
    """DELETE da escola com regra: não remove se houver alunos ou professores vinculados."""
    escola = pedir_escola()
    if escola is None:
        return

    qtd_alunos = len(alunos_da_escola(escola["codigo"]))
    qtd_professores = 0
    for professor in carregar_professores():
        if professor["codigo_escola"] == escola["codigo"]:
            qtd_professores += 1

    if qtd_alunos > 0 or qtd_professores > 0:
        print(f"Não é possível remover: há {qtd_alunos} aluno(s) e "
              f"{qtd_professores} professor(es) vinculados a esta escola.")
        return

    if confirmar(f"Remover {escola['nome']}?"):
        excluir_escola(escola["codigo"])
        print("Escola removida.")


# ---------- Funções do PROFESSOR ----------

def pedir_professor():
    """Pede o código do professor (simula o login do Portal do Professor)."""
    professor = buscar_professor(ler_inteiro("Seu código de professor: "))
    if professor is None:
        print("Professor não encontrado.")
    return professor


def recomendar_trilha():
    """O professor escolhe um aluno da sua escola e indica uma trilha."""
    professor = pedir_professor()
    if professor is None:
        return

    alunos = carregar_alunos()  # lista completa, para salvar depois
    print(f"\nAlunos da sua escola, prof. {professor['nome'].split()[0]}:")
    for aluno in alunos:
        if aluno["codigo_escola"] == professor["codigo_escola"]:
            print("  " + resumo_aluno(aluno))

    matricula = ler_inteiro("Matrícula do aluno: ")

    for aluno in alunos:
        if aluno["matricula"] == matricula and aluno["codigo_escola"] == professor["codigo_escola"]:
            nova_trilha = escolher_trilha()

            if nova_trilha == "" or nova_trilha == aluno["trilha"]:
                print("Nenhuma alteração feita.")
                return

            # Simplificação: uma trilha ativa por vez. Trocar a trilha zera os checkpoints
            # (o XP já conquistado continua com o aluno).
            aluno["trilha"] = nova_trilha
            aluno["concluidos"] = 0
            salvar_alunos(alunos)
            print(f"Trilha '{nova_trilha}' recomendada para {aluno['nome']}!")
            return

    print("Aluno não encontrado na sua escola.")


def acompanhar_alunos():
    """Home do professor: indicadores e alunos que precisam de atenção."""
    professor = pedir_professor()
    if professor is None:
        return

    alunos = alunos_da_escola(professor["codigo_escola"])
    exibir_cabecalho(f"Olá, prof. {professor['nome'].split()[0]}")

    if len(alunos) == 0:
        print("Nenhum aluno vinculado à sua escola.")
        return

    # Indicadores: quantidade de alunos, trilhas em uso e progresso médio
    trilhas_em_uso = []
    soma_progresso = 0
    for aluno in alunos:
        soma_progresso += calcular_progresso(aluno["trilha"], aluno["concluidos"])
        if aluno["trilha"] != "" and aluno["trilha"] not in trilhas_em_uso:
            trilhas_em_uso.append(aluno["trilha"])

    print(f"Alunos: {len(alunos)}  |  Trilhas ativas: {len(trilhas_em_uso)}  |  "
          f"Progresso médio: {round(soma_progresso / len(alunos))}%\n")

    for aluno in alunos:
        progresso = calcular_progresso(aluno["trilha"], aluno["concluidos"])
        situacao = situacao_progresso(aluno["trilha"], progresso)
        print(f"{resumo_aluno(aluno)}  ->  {situacao}")
