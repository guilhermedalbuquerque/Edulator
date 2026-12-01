# EDULATOR • Aprender também é cura

Simulação em terminal (sem interface gráfica) do protótipo EDULATOR, uma plataforma de educação hospitalar.
O sistema tem três perfis, igual à tela inicial do protótipo: **Escola**, **Professor** e **Aluno**.

## Como rodar no VS Code

1. Instale o **Python 3** (python.org). No Windows, marque "Add Python to PATH" durante a instalação.
2. No VS Code, instale a extensão **Python** (da Microsoft, id `ms-python.python`).
3. Abra a pasta `edulator` em **File > Open Folder**.
4. Abra o `main.py` e clique em ▶ (Run Python File), ou rode no terminal:
   ```
   python main.py
   ```

A pasta `database` já vem com dados de exemplo: Escola Horizonte, a profª Marina e os alunos Ruan, Ana, Lucas, Maria e João.

## Estrutura (mesmo modelo do sistema_escolar)

```
edulator/
├── main.py                       # entrada do sistema e menus dos 3 perfis
├── views/menu_view.py            # telas: menus, mapa da trilha, questões, barra de progresso
├── controllers/
│   ├── escola_controller.py      # CRUD de escolas
│   ├── professor_controller.py   # CRUD de professores
│   ├── aluno_controller.py       # CRUD de alunos + estudar trilha + perfil
│   └── painel_controller.py      # recursos que cruzam os cadastros (declaração, avisos, recomendação)
├── models/trilha_model.py        # trilhas, questões, regras de progresso, XP e nível
├── utils/
│   ├── arquivo.py                # leitura e gravação dos .txt
│   └── validacoes.py             # entradas seguras (try/except) e validações
└── database/
    ├── escolas.txt / professores.txt / alunos.txt
    └── declaracoes/              # declarações emitidas (.txt)
```

## Fluxos (baseados no protótipo do Figma)

| Perfil | O que dá para fazer |
|---|---|
| **Escola** | CRUD de escolas, ver alunos vinculados, avisos (aluno em atenção ou com meta alcançada), emitir declaração de conteúdos |
| **Professor** | CRUD de professores, recomendar trilha para aluno, acompanhar alunos (indicadores e situação) |
| **Aluno** | CRUD de alunos, estudar (mapa → checkpoint → quiz → acerto/erro com dica → XP → desafio final), meu perfil |

## Onde estão os requisitos técnicos (SR2)

| Requisito | Onde está no código |
|---|---|
| **Função** | Todo o sistema é dividido em funções. Exemplos: `calcular_progresso`, `calcular_nivel` (models), `ler_inteiro` (utils), `executar_menu` (main.py), que recebe funções como parâmetro |
| **Lista, tupla, dicionário** | **Dicionário**: cada escola, professor e aluno; `TRILHAS`; menus em `main.py`. **Lista**: cadastros carregados (`carregar_alunos()`), linhas da declaração. **Tupla**: checkpoints e alternativas em `trilha_model.py`, registros gravados em `salvar_*()` |
| **CRUD** | 3 CRUDs completos (cadastrar, listar, atualizar, remover) para escola, professor e aluno |
| **Arquivo** | `utils/arquivo.py` lê e grava os `.txt` (`open` com `"r"` e `"w"`), e a declaração é salva em `database/declaracoes/` |
| **Exceção** | `try/except` para `ValueError` (entrada não numérica), `FileNotFoundError` (arquivo ausente), `IndexError` (linha corrompida), `OSError` (falha ao gravar a declaração) e `KeyboardInterrupt`/`EOFError` (encerrar com Ctrl+C) |
| **Complexidade** | Regras de negócio: progresso em %, XP e nível, desafio final, avisos por situação, bloqueio da remoção de escola com vínculos, troca de trilha que zera os checkpoints |

## Regras simplificadas

- O aluno tem uma trilha ativa por vez. Quando o professor troca a trilha, os checkpoints recomeçam do zero, mas o XP fica com o aluno.
- Cada checkpoint vale 40 XP e o desafio final vale 120 XP. A cada 100 XP o aluno sobe um nível.
- Escola, professor e aluno "entram" pelo código ou matrícula (simulação de login, sem senha).
