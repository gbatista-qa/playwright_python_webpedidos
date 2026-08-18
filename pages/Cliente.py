class Cliente:

    def __init__(self, page, id_cliente):
        self.page = page
        self.id_cliente = id_cliente

    def acesso_cliente(self):
        self.page.get_by_role("textbox", name="Busque por Código do Cliente").fill(str(self.id_cliente))
        self.page.get_by_role("textbox", name="Busque por Código do Cliente").press("Enter")
        self.page.locator("#ui-id-6").wait_for(state="visible")
        self.page.locator("#ui-id-6").click()
        self.page.locator("#pesquisaSimples").nth(1).wait_for(state="visible")
        self.page.get_by_role("textbox", name="Busque por Código do Cliente").press("Enter")
