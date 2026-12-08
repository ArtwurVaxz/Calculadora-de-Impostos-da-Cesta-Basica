from collections import namedtuple
from functools import reduce


ALIQUOTA_PADRAO = 0.25

ALIQUOTAS = {
    "cesta_basica": 0.0,
    "reduzido": 0.10,
    "padrao": 0.25
}

Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])


# Semana 3

def aliquota(categoria):
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria desconhecida: {categoria}")
    return ALIQUOTAS[categoria]


def _imposto_com(item, taxa):
    imposto = round(item.preco * taxa, 2)
    return round(imposto * item.quantidade, 2)


def imposto_item(item):
    taxa = aliquota(item.categoria)
    return _imposto_com(item, taxa)


def total_impostos(itens):
    return round(sum(map(imposto_item, itens)), 2)


def _subtotal(itens):
    return round(
        sum(item.preco * item.quantidade for item in itens), 2
    )


def total_compra(itens):
    return round(_subtotal(itens) + total_impostos(itens), 2)


def filtrar_por_categoria(itens, categoria):
    return list(filter(lambda item: item.categoria == categoria, itens))


def ordenar_por_preco(itens, decrescente=False):
    return sorted(itens, key=lambda item: item.preco, reverse=decrescente)


def economia_total(itens):
    valor_normal = sum(
        _imposto_com(item, ALIQUOTA_PADRAO) for item in itens
    )
    return round(valor_normal - total_impostos(itens), 2)


# Semana 4

def criar_calculadora(aliquota_padrao):
    if aliquota_padrao < 0:
        raise ValueError("A alíquota não pode ser negativa.")

    taxas = {
        "cesta_basica": 0.0,
        "reduzido": aliquota_padrao * 0.4,
        "padrao": aliquota_padrao
    }

    def calcular(item):
        if item.categoria not in taxas:
            raise ValueError(f"Categoria desconhecida: {item.categoria}")

        return _imposto_com(item, taxas[item.categoria])

    return calcular


def compor(*funcoes):
    return lambda x: reduce(
        lambda valor, funcao: funcao(valor),
        reversed(funcoes),
        x
    )


def gerar_relatorio(itens):
    itens = list(itens)

    por_categoria = {
        categoria: float(total_compra(
            filtrar_por_categoria(itens, categoria)
        ))
        for categoria in ALIQUOTAS
    }

    return {
        "por_categoria": por_categoria,
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens)
    }