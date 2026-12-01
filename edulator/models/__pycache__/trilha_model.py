"""
MODEL / TRILHAS
---------------
Regras de negócio do EDULATOR (sem input/print, igual ao aluno_model do modelo):
- conteúdo das trilhas de aprendizagem e das questões
- cálculo de progresso, XP e nível do aluno

Estrutura dos dados (lista, tupla e dicionário):
TRILHAS é um DICIONÁRIO:  nome da trilha -> TUPLA de checkpoints
Cada checkpoint é uma TUPLA: (nome, pergunta, alternativas, resposta correta, dica)
Usamos tupla porque o conteúdo das trilhas é fixo (não muda durante o programa).
"""

XP_CHECKPOINT = 40      # XP ganho em cada checkpoint comum
XP_DESAFIO_FINAL = 120  # XP ganho no desafio final (último checkpoint)
XP_POR_NIVEL = 100      # a cada 100 XP o aluno sobe de nível

TRILHAS = {
    "Matemática em ação": (
        ("Números e operações",
         "Quanto é 7 x 8?",
         ("A) 54", "B) 56", "C) 64", "D) 48"),
         "B",
         "7 x 8 é o mesmo que 7 x 4 x 2."),
        ("Frações e porcentagens",
         "Qual fração equivale a 50%?",
         ("A) 1/4", "B) 1/2", "C) 3/4", "D) 2/3"),
         "B",
         "Metade de um inteiro pode ser escrita como 1/2."),
        ("Equações do 1º grau",
         "Em 2x + 4 = 12, quanto vale x?",
         ("A) 3", "B) 8", "C) 4", "D) 6"),
         "C",
         "Aplique a mesma operação dos dois lados para manter a igualdade."),
        ("Desafio final: Feira solidária",
         "Você tem R$ 200 e destina 30% para alimentos. Quanto vai para alimentos?",
         ("A) R$ 30", "B) R$ 60", "C) R$ 70", "D) R$ 140"),
         "B",
         "30% de 200 é o mesmo que 0,3 x 200."),
    ),
    "Ciências para a vida": (
        ("Ecossistemas",
         "Quem produz o próprio alimento por fotossíntese?",
         ("A) Uma árvore", "B) Uma pedra", "C) Um lobo", "D) A água"),
         "A",
         "Pense em quem precisa de luz para produzir alimento."),
        ("Cadeias alimentares",
         "Na cadeia planta -> coelho -> raposa, o coelho é:",
         ("A) Produtor", "B) Decompositor", "C) Consumidor primário", "D) Consumidor terciário"),
         "C",
         "Ele se alimenta diretamente do produtor."),
        ("Saúde coletiva",
         "Qual atitude ajuda a evitar doenças transmitidas pela água?",
         ("A) Beber água sem tratar", "B) Ferver ou filtrar a água",
          "C) Deixar água parada", "D) Jogar lixo no rio"),
         "B",
         "Água tratada elimina microrganismos."),
        ("Desafio final: Horta sustentável",
         "Qual destes materiais pode virar adubo na compostagem?",
         ("A) Plástico", "B) Vidro", "C) Casca de frutas", "D) Metal"),
         "C",
         "Só material orgânico se decompõe e vira adubo."),
    ),
    "Português em prática": (
        ("Leitura e interpretação",
         "A ideia principal de um texto é:",
         ("A) Apenas o título", "B) O assunto central que o autor quer transmitir",
          "C) A última frase", "D) A palavra mais difícil"),
         "B",
         "Pergunte-se: sobre o que o texto fala, no geral?"),
        ("Gêneros textuais",
         "Qual gênero textual tem o objetivo de convencer o leitor?",
         ("A) Receita", "B) Artigo de opinião", "C) Bula de remédio", "D) Lista de compras"),
         "B",
         "Procure o gênero que defende um ponto de vista."),
        ("Produção de textos",
         "Qual palavra liga ideias opostas?",
         ("A) Porque", "B) Além disso", "C) Porém", "D) Então"),
         "C",
         "É uma palavra que indica contraste, como 'mas'."),
        ("Desafio final: Carta ao futuro",
         "Qual é a forma adequada de iniciar uma carta formal?",
         ("A) E aí, beleza?", "B) Prezado(a) senhor(a),", "C) Fala, pessoal!", "D) Oi, sumido!"),
         "B",
         "Cartas formais usam linguagem respeitosa e impessoal."),
    ),
}


def listar_nomes_trilhas():
    """Devolve uma LISTA com o nome de todas as trilhas."""
    return list(TRILHAS.keys())


def trilha_existe(trilha):
    return trilha in TRILHAS


def total_checkpoints(trilha):
    """Quantidade de checkpoints de uma trilha (0 se o aluno não tem trilha)."""
    if not trilha_existe(trilha):
        return 0
    return len(TRILHAS[trilha])


def obter_checkpoint(trilha, indice):
    """Devolve a tupla do checkpoint na posição 'indice'."""
    return TRILHAS[trilha][indice]


def eh_desafio_final(trilha, indice):
    """O último checkpoint da trilha é sempre o desafio final."""
    return indice == total_checkpoints(trilha) - 1


def xp_do_checkpoint(trilha, indice):
    if eh_desafio_final(trilha, indice):
        return XP_DESAFIO_FINAL
    return XP_CHECKPOINT


def calcular_progresso(trilha, concluidos):
    """Progresso em porcentagem (0 a 100)."""
    total = total_checkpoints(trilha)
    if total == 0:
        return 0
    return round(concluidos / total * 100)


def calcular_nivel(xp):
    """Nível 1 com 0-99 XP, nível 2 com 100-199 XP, e assim por diante."""
    return xp // XP_POR_NIVEL + 1


def conteudos_concluidos(trilha, concluidos):
    """LISTA com o nome dos checkpoints já concluídos (usada na declaração)."""
    nomes = []
    for indice in range(concluidos):
        nome = obter_checkpoint(trilha, indice)[0]
        nomes.append(nome)
    return nomes


def situacao_progresso(trilha, progresso):
    """Classifica o aluno para os avisos da escola e do professor."""
    if not trilha_existe(trilha):
        return "SEM TRILHA"
    if progresso == 100:
        return "META ALCANÇADA"
    if progresso < 50:
        return "EM ATENÇÃO"
    return "EM ANDAMENTO"
