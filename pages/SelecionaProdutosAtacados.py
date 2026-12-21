from data.ProdutosAtacado import PRODUTOS_ATACADO, LINHA_PRODUTOS_ATACADO
class SelecionarProdutosAtacado:
    def __init__(self, page):
        self.page = page

    def pesquisa_produtos_atacado(self):
        self.page.get_by_role("textbox", name="Pesquise o produto por código").click()
        self.page.wait_for_timeout(3000)  # Espera 3 segundos
        self.page.get_by_role("textbox", name="Pesquise o produto por código").fill()
        self.page.wait_for_timeout(3000)  # Espera 3 segundos
        produto = self.page.locator(f"#form_{LINHA_PRODUTOS_ATACADO}")
        produto.wait_for(state="visible")
        produto.click()
    #
    # def selecionar_lentes_atacado(self, dioptria, quantidade):
    #     escolha = self.page.locator(f"#CSTVII{dioptria}")
    #     escolha.click()
    #     quantos = self.page.locator(f"#CSTVII{dioptria}")
    #     quantos.fill(str(quantidade))


    def selecionar_lentes_atacado(self, lentes):
        for dioptria, quantidade in lentes.items():
            campo = self.page.locator(f"#CSTVII{dioptria}")
            campo.click()  # volta a clicar, como no seu código original
            campo.fill(str(quantidade))
            campo.press("Tab")  # tira o foco e confirma a quantidade

    def add_carrinho(self):
        self.page.locator("div").filter(has_text=".fil0AddCarrinho {fill:var(--").click(force=True)
        self.page.locator("a.BtnAdicionarCarrinho").first.click(force=True)
        self.page.get_by_role("link", description="Adicionar ao Carrinho", exact=True).click(force=True)
        botao = self.page.get_by_role("button", name="Finalizar Pedido").first
        botao.wait_for(state="visible")
        botao.click()
        self.page.get_by_role("textbox", name="Solicitante*").click()
        self.page.get_by_role("textbox", name="Solicitante*").fill("testeplaywright")
        self.page.get_by_text("ENVIAR PEDIDO").click()
        self.page.get_by_role("button", name="FECHAMENTO").click()
        self.page.get_by_role("link", name="Fechar", exact=True).click()


