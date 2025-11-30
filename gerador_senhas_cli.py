#!/usr/bin/env python3
"""
Gerador de senhas seguras (CLI)

Recursos:
- Usa 'secrets' para aleatoriedade criptográfica.
- Permite escolher tamanho, conjuntos de caracteres e evitar ambíguos.
- Garante (opcionalmente) ao menos um de cada tipo selecionado.
- Calcula entropia aproximada (bits).

Exemplos:
    python gerador_senhas_cli.py
    python gerador_senhas_cli.py -n 5 -t 20 --sem-simbolos --evitar-ambiguos
    python gerador_senhas_cli.py -t 24 --sem-simbolos --sem-requisitos
"""

import secrets
import string
import argparse
import math

# Caracteres potencialmente confusos visualmente
AMBIGUOS = set("l1I0O|`'\" (){}[]<>.,;:")


def construir_alfabeto(
    incluir_minusculas=True,
    incluir_maiusculas=True,
    incluir_digitos=True,
    incluir_simbolos=True,
    evitar_ambiguos=False,
):
    """Constroi o alfabeto conforme opções selecionadas."""
    alfabeto = ""
    if incluir_minusculas:
        alfabeto += string.ascii_lowercase
    if incluir_maiusculas:
        alfabeto += string.ascii_uppercase
    if incluir_digitos:
        alfabeto += string.digits
    if incluir_simbolos:
        alfabeto += string.punctuation

    if evitar_ambiguos:
        alfabeto = "".join(ch for ch in alfabeto if ch not in AMBIGUOS)

    if not alfabeto:
        raise ValueError("Alfabeto vazio: selecione ao menos um conjunto de caracteres.")
    return alfabeto


def gerar_senha(
    tamanho,
    alfabeto,
    requer_minuscula=True,
    requer_maiuscula=True,
    requer_digito=True,
    requer_simbolo=True,
):
    """Gera senha atendendo requisitos mínimos e embaralhando os caracteres."""
    requisitos = []
    if requer_minuscula and any(c.islower() for c in alfabeto):
        requisitos.append(secrets.choice([c for c in alfabeto if c.islower()]))
    if requer_maiuscula and any(c.isupper() for c in alfabeto):
        requisitos.append(secrets.choice([c for c in alfabeto if c.isupper()]))
    if requer_digito and any(c.isdigit() for c in alfabeto):
        requisitos.append(secrets.choice([c for c in alfabeto if c.isdigit()]))
    if requer_simbolo and any(c in string.punctuation for c in alfabeto):
        requisitos.append(secrets.choice([c for c in alfabeto if c in string.punctuation]))

    if tamanho < len(requisitos):
        raise ValueError(
            f"Tamanho insuficiente para cumprir requisitos mínimos ({len(requisitos)})."
        )

    # Preenche o restante aleatoriamente
    restante = [secrets.choice(alfabeto) for _ in range(tamanho - len(requisitos))]
    senha_lista = requisitos + restante

    # Embaralha para não haver padrões previsíveis (Fisher-Yates com secrets.randbelow)
    for i in range(len(senha_lista) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        senha_lista[i], senha_lista[j] = senha_lista[j], senha_lista[i]

    return "".join(senha_lista)


def entropia_bits(tamanho, tamanho_alfabeto):
    """Aproximação da entropia: H ≈ tamanho * log2(|alfabeto|)."""
    return tamanho * math.log2(tamanho_alfabeto)


def parse_args():
    parser = argparse.ArgumentParser(description="Gerador de senhas seguras")
    parser.add_argument("-n", "--numero", type=int, default=1, help="Quantas senhas gerar")
    parser.add_argument("-t", "--tamanho", type=int, default=16, help="Tamanho da senha")
    parser.add_argument("--sem-minusculas", action="store_true", help="Não incluir letras minúsculas")
    parser.add_argument("--sem-maiusculas", action="store_true", help="Não incluir letras maiúsculas")
    parser.add_argument("--sem-digitos", action="store_true", help="Não incluir dígitos")
    parser.add_argument("--sem-simbolos", action="store_true", help="Não incluir símbolos")
    parser.add_argument(
        "--evitar-ambiguos",
        action="store_true",
        help="Evitar caracteres ambíguos (l, 1, I, 0, O, etc.)",
    )
    parser.add_argument(
        "--sem-requisitos",
        action="store_true",
        help="Não exigir pelo menos um de cada tipo selecionado",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    alfabeto = construir_alfabeto(
        incluir_minusculas=not args.sem_minusculas,
        incluir_maiusculas=not args.sem_maiusculas,
        incluir_digitos=not args.sem_digitos,
        incluir_simbolos=not args.sem_simbolos,
        evitar_ambiguos=args.evitar_ambiguos,
    )

    for _ in range(args.numero):
        senha = gerar_senha(
            tamanho=args.tamanho,
            alfabeto=alfabeto,
            requer_minuscula=not args.sem_requisitos and not args.sem_minusculas,
            requer_maiuscula=not args.sem_requisitos and not args.sem_maiusculas,
            requer_digito=not args.sem_requisitos and not args.sem_digitos,
            requer_simbolo=not args.sem_requisitos and not args.sem_simbolos,
        )
        h = entropia_bits(len(senha), len(alfabeto))
        print(f"{senha}   (≈ {h:.1f} bits de entropia)")


if __name__ == "__main__":
    main()
