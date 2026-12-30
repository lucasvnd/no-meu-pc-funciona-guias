from precos import PRECOS


def soma(itens):
    return sum(PRECOS[item] for item in itens)


def troco(total, pago):
    valor = total - pago
    return valor
