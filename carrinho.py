from produtos import ALIQUOTA_PADRAO, Produto


class Carrinho:
    def __init__(self):
        self._itens = {}

    def adicionar(self, produto, quantidade=1):
        if not isinstance(produto, Produto):
            raise TypeError("Produto inválido.")

        if not isinstance(quantidade, int) or isinstance(quantidade, bool) or quantidade < 1:
            raise ValueError("A quantidade deve ser maior ou igual a 1.")

        if produto.nome in self._itens:
            item, qtd = self._itens[produto.nome]
            self._itens[produto.nome] = (item, qtd + quantidade)
        else:
            self._itens[produto.nome] = (produto, quantidade)

    def remover(self, nome):
        del self._itens[nome]

    def subtotal(self):
        total = sum(produto.preco * qtd for produto, qtd in self._itens.values())
        return round(total, 2)

    def total_impostos(self):
        total = sum(produto.imposto() * qtd for produto, qtd in self._itens.values())
        return round(total, 2)

    def total(self):
        return round(self.subtotal() + self.total_impostos(), 2)

    def economia(self):
        valor_normal = sum(
            round(produto.preco * ALIQUOTA_PADRAO, 2) * qtd
            for produto, qtd in self._itens.values()
        )

        return round(valor_normal - self.total_impostos(), 2)

    def __len__(self):
        return sum(qtd for produto, qtd in self._itens.values())

    def __contains__(self, nome):
        return nome in self._itens