import os

from playwright.sync_api import TimeoutError
class Login:
    def __init__(self, page: object) -> None:
        self.page = page
        self.mensagem_erro = page.locator(".alert-danger li")
        self.campo_busca_cliente = page.get_by_role("textbox", name="Busque por Código do Cliente")



    def logar_usuario(self):
        usuario = os.environ["WEBPEDIDOS_USUARIO"]
        senha = os.environ["WEBPEDIDOS_SENHA"]
        try:
            self.page.get_by_role("textbox", name="Informe seu login").fill(usuario)
            self.page.get_by_role("textbox", name="Informe seu login").press("Tab")
            self.page.get_by_role("textbox", name="Informe sua senha").fill(senha)
            self.page.get_by_role("button", name="Entrar").click()
            self.page.get_by_role("textbox", name="Busque por Código do Cliente").wait_for(timeout=5000)
            print("Login realizado com sucesso.")
        except TimeoutError:
            print("Falha ao realizar login.")

    def tentar_login(self, usuario, senha):
        """Envia o login sem esperar sucesso (usado nos testes negativos)."""
        self.page.get_by_role("textbox", name="Informe seu login").fill(usuario)
        self.page.get_by_role("textbox", name="Informe sua senha").fill(senha)
        self.page.get_by_role("button", name="Entrar").click()
