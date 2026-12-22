import re

from playwright.sync_api import expect

from pages.AcessoSite import AcessoSite
from pages.Login import Login
from data.DadosLogin import LOGIN_SENHA_INCORRETA, MENSAGEM_LOGIN_INVALIDO


def test_login_senha_incorreta(page):
    acesso_site = AcessoSite(page)
    login = Login(page)

    acesso_site.acesso_site()  # Acesso ao site
    login.tentar_login(**LOGIN_SENHA_INCORRETA)  # Login com a senha errada

    # O sistema deve mostrar o erro e continuar na tela de login
    expect(login.mensagem_erro).to_have_text(MENSAGEM_LOGIN_INVALIDO)
    expect(page).to_have_url(re.compile(r"/auth/login"))
    expect(login.campo_busca_cliente).not_to_be_visible()
