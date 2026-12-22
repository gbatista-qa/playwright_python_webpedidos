from playwright.sync_api import TimeoutError


class EscolhaEmpresa:
    def __init__(self, page, empresa):
        self.page = page
        self.empresa = empresa

    def escolha_Empresa(self):
        # A tela de empresa nem sempre aparece depois da escolha do cliente
        opcao = self.page.locator(f"#empCodigo_{self.empresa}")
        try:
            opcao.wait_for(state="visible", timeout=5000)
        except TimeoutError:
            return
        opcao.click()
