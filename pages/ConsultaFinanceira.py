class ConsultaFinanceira:
    def __init__(self, page):
        self.page = page
        self.menu_rotinas = page.locator("a.BtnSubmenu_Extrato")
        self.link_consulta = page.get_by_role("link", name="Consulta Financeira")
        # O título guarda a linha digitável em um campo "linha_<documento>".
        # Nem todo título tem linha, então só interessam os campos preenchidos.
        self.linhas_preenchidas = page.locator('input[id^="linha_"][value]:not([value=""])')
        # O sweetalert só recebe esta classe enquanto a mensagem está aberta
        self.modal = page.locator(".swal-overlay--show-modal")
        self.mensagem = self.modal.locator(".swal-text")

    def acessar(self):
        self.menu_rotinas.click()
        self.link_consulta.click()
        self.page.wait_for_url("**/financeiros")

    def copiar_linha_digitavel(self):
        """Clica em "Linha digitável" do primeiro título que tem linha disponível."""
        documento = self.linhas_preenchidas.first.get_attribute("id").removeprefix("linha_")
        self.page.locator(f"""a[onclick*="copia('{documento}')"]""").click()

    def confirmar_mensagem(self):
        self.modal.get_by_role("button", name="OK").click()
