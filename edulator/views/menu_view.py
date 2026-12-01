"""
VIEW / MENUS
------------
Tudo o que é só "tela" (menus e desenhos no terminal) fica aqui.
A view não salva nem calcula nada: só exibe.
"""


def exibir_cabecalho(titulo):
    print("\n" + "=" * 45)
    print(f" {titulo}")
    print("=" * 45)


def exibir_menu_principal():
    exibir_cabecalho("EDULATOR • Aprender também é cura")
    print("Como você quer entrar?")
    print("1 - Sou escola")
    print("2 - Sou professor")
    print("3 - Sou aluno")
    print("0 - Sair")


def exibir_menu_escola():
    exibir_cabecalho("PORTAL DA ESCOLA")
    print("1 - Cadastrar escola")
    print("2 - Listar escolas")
    print("3 - Atualizar escola")
    print("4 - Remover escola")
    print("5 - Ver alunos vinculados")
    print("6 - Emitir declaração de conteúdos")
    print("7 - Avisos")
    print("0 - Voltar")


def exibir_menu_professor():
    exibir_cabecalho("PORTAL DO PROFESSOR")
    print("1 - Cadastrar professor")
    print("2 - Listar professores")
    print("3 - Atualizar professor")
    print("4 - Remover professor")
    print("5 - Recomendar trilha para aluno")
    print("6 - Acompanhar meus alunos")
    print("0 - Voltar")


def exibir_menu_aluno():
    exibir_cabecalho("ÁREA DO ALUNO")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Atualizar aluno")
    print("4 - Remover aluno")
    print("5 - Estudar (continuar minha trilha)")
    print("6 - Meu perfil")
    print("0 - Voltar")


def barra_progresso(porcentagem, tamanho=20):
    """Devolve uma barra de texto, ex.: [########------------] 40%"""
    cheios = round(porcentagem / 100 * tamanho)
    return "[" + "#" * cheios + "-" * (tamanho - cheios) + f"] {porcentagem}%"


def exibir_mapa_trilha(trilha, checkpoints, concluidos):
    """
    Mostra o "mapa" da trilha (tela de mapa do protótipo).
    checkpoints: tupla de checkpoints da trilha
    concluidos: quantos o aluno já fez
    """
    print(f"\nMAPA DA TRILHA: {trilha}")

    for indice, checkpoint in enumerate(checkpoints):
        nome = checkpoint[0]

        if indice < concluidos:
            status = "[✓] Feito"
        elif indice == concluidos:
            status = "[>] AGORA"
        else:
            status = "[ ] Bloqueado"

        print(f"  {indice + 1:02d}. {nome:<35} {status}")


def exibir_questao(nome_checkpoint, pergunta, alternativas):
    """Mostra a questão do checkpoint (tela de quiz do protótipo)."""
    exibir_cabecalho(f"Checkpoint: {nome_checkpoint}")
    print(pergunta)
    for alternativa in alternativas:
        print("  " + alternativa)
