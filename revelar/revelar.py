"""Revela e remove caracteres do bloco Unicode Tags (U+E0000-E007F).

Uso:  python revelar.py ARQUIVO...            (mostra o que esta escondido; sai 1 se achar)
      python revelar.py --limpar ARQUIVO...   (grava ARQUIVO.limpo, sem os caracteres)
As bandeiras da Inglaterra, Escocia e Pais de Gales sao feitas com esses caracteres
e ficam como estao. Outros invisiveis (largura zero, bidi) nao sao tratados aqui.
"""
import re
import sys
from pathlib import Path

BANDEIRAS = ["\U0001F3F4" + "".join(chr(0xE0000 + ord(c)) for c in s) + "\U000E007F"
             for s in ("gbeng", "gbsct", "gbwls")]
ACHA = re.compile("(" + "|".join(BANDEIRAS) + ")|([\U000E0000-\U000E007F]+)")


def escondidos(texto):
    """Lista de (linha, quantidade, texto revelado)."""
    saida = []
    for m in ACHA.finditer(texto):
        if m[2]:
            claro = "".join(chr(ord(c) - 0xE0000) if 0xE0020 <= ord(c) <= 0xE007E
                            else f"<U+{ord(c):05X}>" for c in m[2])
            saida.append((texto.count("\n", 0, m.start()) + 1, len(m[2]), claro))
    return saida


def limpar(texto):
    return ACHA.sub(lambda m: m[1] or "", texto)


def main(args):
    apagar = "--limpar" in args
    achou = False
    for nome in (a for a in args if a != "--limpar"):
        texto = Path(nome).read_bytes().decode("utf-8", errors="replace")
        itens = escondidos(texto)
        achou |= bool(itens)
        print(f"{nome}: {sum(i[1] for i in itens)} caracteres escondidos")
        for linha, n, claro in itens:
            print(f"  linha {linha} ({n}): {claro}")
        if apagar:
            Path(nome + ".limpo").write_bytes(limpar(texto).encode("utf-8"))
            print(f"  limpo: {nome}.limpo")
    return 1 if achou and not apagar else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
