"""
CONTROLLER / ALUNO  —  CRUD 3 de 3  +  jornada de aprendizagem
--------------------------------------------------------------
Cada aluno é um DICIONÁRIO:
    {"matricula": 1, "nome": "...", "idade": 13, "serie": "8º ano",
     "codigo_escola": 1, "hospital": "...", "trilha": "...",
     "concluidos": 2, "xp": 80}

- "hospital": onde o aluno está internado (foco do EDULATOR: educação hospitalar)
- "trilha": trilha ativa ("" = nenhuma)
- "concluidos": quantos checkpoints da trilha ele já fez
- "xp": pontos acumulados (gamificação)

Salvo em database/alunos.txt
Linha: matricula;nome;idade;serie;codigo_escola;hospital;trilha;concluidos;xp
"""

from utils.arquivo import ler_linhas, gravar_linhas, proximo_codigo
from utils.validacoes import (ler_nome, ler_texto, ler_inteiro, ler_atualizacao,
                              ler_inteiro_atualizacao, validar_nome, confirmar)
from controllers.escola_controller import escolher_escola, nome_da_escola
from models.trilha_model import (TRILHAS, listar_nomes_trilhas, total_checkpoints,
                                 obter_checkpoint, eh_desafio_final, xp_do_checkpoint,
                                 calcular_progresso, calcular_nivel)
from views.menu_view import (exibir_cabecalho, exibir_mapa_trilha,
                             exibir_questao, barra_progresso)

ARQUIVO = "alunos.txt"


# ---------- Funções de apoio ----------

def carregar_alunos():
    alunos = []

    for dados in ler_linhas(ARQUIVO):
        try:
            aluno = {
                "matricula": int(dados[0]),
                "nome": dados[1],
                "idade": int(dados[2]),
                "serie": dados[3],
                "codigo_escola": int(dados[4]),
                "hospital": dados[5],
                "trilha": dados[6],
                "concluidos": int(dados[7]),
                "xp": int(dados[8]),
            }
            alunos.append(aluno)

        except (IndexError, ValueError):
            print("Aviso: uma linha inválida de alunos.txt foi ignorada.")

    return alunos


def salvar_alunos(alunos):
    registros = []
    for a in alunos:
        registros.append((a["matricula"], a["nome"], a["idade"], a["serie"],
                          a["codigo_escola"], a["hospital"], a["trilha"],
                          a["concluidos"], a["xp"]))
    gravar_linhas(ARQUIVO, registros)


def buscar_aluno(matricula):
    for aluno in carregar_alunos():
        if aluno["matricula"] == matricula:
            return aluno
    return None


def escolher_trilha():
    """Mostra as trilhas disponíveis e devolve o nome escolhido ("" = nenhuma)."""
    nomes = listar_nomes_trilhas()

    print("Trilhas disponíveis:")
    for indice, nome in enumerate(nomes):
        print(f"  {indice + 1} - {nome} ({total_checkpoints(nome)} checkpoints)")
    print("  0 - Nenhuma por enquanto")

    opcao = ler_inteiro("Escolha a trilha: ", 0, len(nomes))
    if opcao == 0:
        return ""
    return nomes[opcao - 1]


def resumo_aluno(aluno):
    """Texto de uma linha com os dados principais do aluno (usado em várias listagens)."""
    if aluno["trilha"] == "":
        trilha = "Sem trilha"
    else:
        progresso = calcular_progresso(aluno["trilha"], aluno["concluidos"])
        trilha = f"{aluno['trilha']} {barra_progresso(progresso, 10)}"

    return (f"[{aluno['matricula']}] {aluno['nome']} | {aluno['serie']} | "
            f"Nível {calcular_nivel(aluno['xp'])} | {trilha}")


# ---------- CRUD ----------

def cadastrar_aluno():
    """CREATE — o aluno é vinculado a uma escola e a um hospital."""
    print("\n--- Cadastrar aluno ---")

    codigo_escola = escolher_escola()
    if codigo_escola is None:
        return

    alunos = carregar_alunos()

    aluno = {
        "matricula": proximo_codigo(alunos, "matricula"),
        "nome": ler_nome("Nome do aluno: "),
        "idade": ler_inteiro("Idade: ", 5, 21),
        "serie": ler_texto("Série/turma (ex.: 7º ano A): "),
        "codigo_escola": codigo_escola,
        "hospital": ler_texto("Hospital onde está internado: "),
        "trilha": escolher_trilha(),
        "concluidos": 0,
        "xp": 0,
    }

    alunos.append(aluno)
    salvar_alunos(alunos)
    print(f"Aluno cadastrado! Matrícula: {aluno['matricula']}")


def listar_alunos():
    """READ"""
    alunos = carregar_alunos()

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    print("\n--- Alunos cadastrados ---")
    for aluno in alunos:
        print(resumo_aluno(aluno))
        print(f"     Escola: {nome_da_escola(aluno['codigo_escola'])} | "
              f"Hospital: {aluno['hospital']}")


def atualizar_aluno():
    """UPDATE — dados cadastrais. A trilha é trocada pelo professor (recomendação)."""
    alunos = carregar_alunos()
    matricula = ler_inteiro("Matrícula do aluno que deseja atualizar: ")

    for a in alunos:
        if a["matricula"] == matricula:
            print("Pressione Enter para manter o valor atual.")
            a["nome"] = ler_atualizacao("Nome", a["nome"], validar_nome)
            a["idade"] = ler_inteiro_atualizacao("Idade", a["idade"], 5, 21)
            a["serie"] = ler_atualizacao("Série/turma", a["serie"])
            a["hospital"] = ler_atualizacao("Hospital", a["hospital"])

            if confirmar("Deseja trocar a escola do aluno?"):
                nova_escola = escolher_escola()
                if nova_escola is not None:
                    a["codigo_escola"] = nova_escola

            salvar_alunos(alunos)
            print("Aluno atualizado!")
            return

    print("Aluno não encontrado.")


def remover_aluno():
    """DELETE"""
    alunos = carregar_alunos()
    matricula = ler_inteiro("Matrícula do aluno que deseja remover: ")

    for a in alunos:
        if a["matricula"] == matricula:
            if confirmar(f"Remover {a['nome']}?"):
                alunos.remove(a)
                salvar_alunos(alunos)
                print("Aluno removido.")
            return

    print("Aluno não encontrado.")


# ---------- Jornada de aprendizagem (fluxo do aluno no protótipo) ----------

def estudar():
    """
    Simula o fluxo: mapa da trilha -> checkpoint -> quiz -> acerto/erro -> XP.
    Se errar, mostra a dica e deixa tentar de novo (como na tela "Quase lá!").
    """
    alunos = carregar_alunos()
    matricula = ler_inteiro("Sua matrícula: ")

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            break
    else:
        # o "else" do for só roda se o break não aconteceu (aluno não achado)
        print("Aluno não encontrado.")
        return

    trilha = aluno["trilha"]
    if trilha == "":
        print("Você ainda não tem trilha. Peça ao seu professor uma recomendação!")
        return

    print(f"\nOi, {aluno['nome'].split()[0]}! Vamos aprender?")

    # Repete enquanto houver checkpoints e o aluno quiser continuar
    while aluno["concluidos"] < total_checkpoints(trilha):
        exibir_mapa_trilha(trilha, TRILHAS[trilha], aluno["concluidos"])

        if not confirmar("\nAbrir o próximo checkpoint?"):
            break

        indice = aluno["concluidos"]
        nome, pergunta, alternativas, correta, dica = obter_checkpoint(trilha, indice)  # desempacota a tupla

        acertou = False
        while not acertou:
            exibir_questao(nome, pergunta, alternativas)
            resposta = input("Sua resposta (A, B, C ou D): ").strip().upper()

            if resposta not in ("A", "B", "C", "D"):
                print("Digite apenas A, B, C ou D.")
            elif resposta == correta:
                acertou = True
            else:
                print("\nQuase lá! Essa não é a resposta correta.")
                print(f"Dica: {dica}")
                if not confirmar("Tentar novamente?"):
                    salvar_alunos(alunos)
                    return

        # Acertou: ganha XP e avança na trilha
        ganho = xp_do_checkpoint(trilha, indice)
        nivel_antes = calcular_nivel(aluno["xp"])
        aluno["xp"] += ganho
        aluno["concluidos"] += 1
        salvar_alunos(alunos)  # salva a cada checkpoint para não perder o progresso

        print(f"\nVocê acertou! +{ganho} XP  |  Checkpoint concluído")
        if calcular_nivel(aluno["xp"]) > nivel_antes:
            print(f"Subiu para o nível {calcular_nivel(aluno['xp'])}!")

        if eh_desafio_final(trilha, indice):
            print(f"\n★ DESAFIO CONCLUÍDO! Você terminou {trilha}!")
            print("A escola já pode emitir sua declaração de conteúdos.")

    if aluno["concluidos"] == total_checkpoints(trilha):
        print("Trilha 100% concluída. Peça uma nova recomendação ao professor!")


def ver_perfil():
    """Tela 'Meu perfil' do protótipo."""
    aluno = buscar_aluno(ler_inteiro("Sua matrícula: "))

    if aluno is None:
        print("Aluno não encontrado.")
        return

    exibir_cabecalho("MEU PERFIL")
    print(f"Nome: {aluno['nome']}  |  {aluno['serie']}  |  {aluno['idade']} anos")
    print(f"Escola: {nome_da_escola(aluno['codigo_escola'])}")
    print(f"Hospital: {aluno['hospital']}")
    print(f"Nível {calcular_nivel(aluno['xp'])}  |  {aluno['xp']} XP")

    if aluno["trilha"] == "":
        print("Trilha atual: nenhuma")
    else:
        progresso = calcular_progresso(aluno["trilha"], aluno["concluidos"])
        print(f"Trilha atual: {aluno['trilha']}")
        print(f"Progresso: {barra_progresso(progresso)}  "
              f"({aluno['concluidos']}/{total_checkpoints(aluno['trilha'])} checkpoints)")
