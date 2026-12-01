"""
UTILS / VALIDAÇÕES

Funções que leem dados do teclado e só aceitam valores válidos.
Aqui fica o tratamento de EXCEÇÕES de entrada (ex.: digitar letra onde é número).
"""


def validar_nome(nome):
    """Nome só pode ter letras e espaços (acentos são aceitos)."""
    return nome.replace(" ", "").isalpha()


def validar_email(email):
    """Validação simples: precisa ter @ e ponto."""
    return "@" in email and "." in email and " " not in email


def ler_texto(mensagem):
    """Lê um texto obrigatório. Não aceita vazio nem ';' (o ';' separa os campos no arquivo)."""
    while True:
        texto = input(mensagem).strip()
        if texto == "":
            print("Campo obrigatório.")
        elif ";" in texto:
            print("Não use o caractere ';'.")
        else:
            return texto


def ler_opcional(mensagem):
    """Lê um texto que pode ficar vazio (ex.: código INEP)."""
    while True:
        texto = input(mensagem).strip()
        if ";" in texto:
            print("Não use o caractere ';'.")
        else:
            return texto


def ler_nome(mensagem):
    """Lê um nome e repete a pergunta até ser válido."""
    while True:
        nome = ler_texto(mensagem)
        if validar_nome(nome):
            return nome
        print("Nome inválido. Use apenas letras.")


def ler_email(mensagem):
    """Lê um e-mail e repete a pergunta até ser válido."""
    while True:
        email = ler_texto(mensagem)
        if validar_email(email):
            return email
        print("E-mail inválido. Exemplo: nome@escola.edu.br")


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """
    Lê um número inteiro.
    EXCEÇÃO: se o usuário digitar algo que não é número, o int() gera
    ValueError. O except captura o erro e pede de novo, sem travar o programa.
    """
    while True:
        try:
            valor = int(input(mensagem))

            if minimo is not None and valor < minimo:
                print(f"O valor mínimo é {minimo}.")
            elif maximo is not None and valor > maximo:
                print(f"O valor máximo é {maximo}.")
            else:
                return valor

        except ValueError:
            print("Valor inválido. Digite apenas números.")


def ler_atualizacao(mensagem, valor_atual, validador=None):
    """
    Usada no UPDATE dos CRUDs: se o usuário apertar Enter, mantém o valor atual.
    "validador" é uma função opcional (ex.: validar_email) que confere o novo valor.
    """
    while True:
        novo = ler_opcional(f"{mensagem} [{valor_atual}]: ")

        if novo == "":
            return valor_atual
        if validador is None or validador(novo):
            return novo

        print("Valor inválido, tente novamente.")


def ler_inteiro_atualizacao(mensagem, valor_atual, minimo, maximo):
    """Igual ao ler_atualizacao, mas para números inteiros (ex.: idade)."""
    while True:
        texto = input(f"{mensagem} [{valor_atual}]: ").strip()

        if texto == "":
            return valor_atual

        try:
            valor = int(texto)
            if minimo <= valor <= maximo:
                return valor
            print(f"Digite um valor entre {minimo} e {maximo}.")
        except ValueError:
            print("Valor inválido. Digite apenas números.")


def confirmar(mensagem):
    """Pergunta de sim/não. Devolve True para 's'."""
    while True:
        resposta = input(f"{mensagem} (s/n): ").strip().lower()
        if resposta in ("s", "n"):  # tupla com as respostas aceitas
            return resposta == "s"
        print("Responda com 's' ou 'n'.")
