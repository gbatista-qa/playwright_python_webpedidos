from playwright.sync_api import TimeoutError, expect


class Contrato:
    """Campo "Contratos", presente nas telas de Laboratório e de conclusão do Atacado."""

    def __init__(self, page):
        self.campo = page.locator("#select2-contratos-container")
        self.opcoes = page.locator("#select2-contratos-results")

    def selecionar_se_visivel(self, contrato):
        """Escolhe o contrato se o campo aparecer; senão, o pedido segue sem ele."""
        try:
            self.campo.wait_for(state="visible", timeout=5000)
        except TimeoutError:
            return

        self.campo.click()
        # exact evita escolher "TESTE QA 21/09" ou outro nome parecido
        self.opcoes.get_by_role("option", name=contrato, exact=True).click()
        expect(self.campo).to_have_text(contrato)
