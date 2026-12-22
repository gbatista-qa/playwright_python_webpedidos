import re


class TipoPedido:
    def __init__(self, page):
        self.page = page

    def selecionar_tipo(self, tipo_pedido=""):
        try:
            # O cartão da home é achado pelo nome visível ou pela dica (tooltip)
            cartoes = self.page.locator("a:has(.mudaFormulario)")
            nome = re.compile(rf"^\s*{re.escape(tipo_pedido)}\s*$", re.IGNORECASE)
            por_nome = cartoes.filter(has=self.page.get_by_text(nome))
            por_dica = self.page.locator(f'a[data-original-title="{tipo_pedido}"]:has(.mudaFormulario)')
            por_nome.or_(por_dica).click()

            print(f"Tipo do pedido '{tipo_pedido}' selecionado com sucesso")

        except TimeoutError:
            print(f"Não foi possível selecionar o tipo do pedido '{tipo_pedido}'")
