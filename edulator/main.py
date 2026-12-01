"""
EDULATOR • Aprender também é cura
=================================
Simulação em terminal do protótipo EDULATOR (educação hospitalar).
Três perfis, igual à tela inicial do protótipo: Escola, Professor e Aluno.

Organização (mesmo modelo do sistema_escolar):
    main.py        -> ponto de entrada; controla os menus
    views/         -> telas e menus (só exibe)
    controllers/   -> CRUDs (escola, professor, aluno) e funcionalidades
    models/        -> regras de negócio (trilhas, progresso, XP, nível)
    utils/         -> leitura/gravação de arquivos e validações
    database/      -> arquivos .txt com os dados

Para rodar: abra a pasta "edulator" no VS Code e execute este arquivo.
"""

from views.menu_view import (exibir_menu_principal, exibir_menu_escola,
                             exibir_menu_professor, exibir_menu_aluno)
from controllers.escola_controller import cadastrar_escola, listar_escolas, atualizar_escola
from controllers.professor_controller import (cadastrar_professor, listar_professores,
                                              atualizar_professor, remover_professor)
from controllers.aluno_controller import (cadastrar_aluno, listar_alunos, atualizar_aluno,
                                          remover_aluno, estudar, ver_perfil)
from controllers.painel_controller import (ver_alunos_vinculados, ver_avisos,
                                           emitir_declaracao, remover_escola_segura,
                                           recomendar_trilha, acompanhar_alunos)


def executar_menu(exibir_menu, acoes):
    """
    Função genérica de menu, usada pelos três perfis.
    exibir_menu: função que mostra as opções na tela
    acoes: DICIONÁRIO  opção digitada -> função que será executada
    """
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            return
        elif opcao in acoes:
            acoes[opcao]()   # chama a função guardada no dicionário
        else:
            print("Opção inválida.")


def menu_escola():
    executar_menu(exibir_menu_escola, {
        "1": cadastrar_escola,
        "2": listar_escolas,
        "3": atualizar_escola,
        "4": remover_escola_segura,
        "5": ver_alunos_vinculados,
        "6": emitir_declaracao,
        "7": ver_avisos,
    })


def menu_professor():
    executar_menu(exibir_menu_professor, {
        "1": cadastrar_professor,
        "2": listar_professores,
        "3": atualizar_professor,
        "4": remover_professor,
        "5": recomendar_trilha,
        "6": acompanhar_alunos,
    })


def menu_aluno():
    executar_menu(exibir_menu_aluno, {
        "1": cadastrar_aluno,
        "2": listar_alunos,
        "3": atualizar_aluno,
        "4": remover_aluno,
        "5": estudar,
        "6": ver_perfil,
    })


def main():
    # Tela "Como você quer entrar?" do protótipo
    executar_menu(exibir_menu_principal, {
        "1": menu_escola,
        "2": menu_professor,
        "3": menu_aluno,
    })
    print("Até logo! Hospitalização não deve interromper o futuro de ninguém.")


# EXCEÇÃO: Ctrl+C (KeyboardInterrupt) ou fim da entrada (EOFError)
# encerram o programa sem mostrar mensagem de erro no terminal
try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\n\nSistema encerrado pelo usuário.")
