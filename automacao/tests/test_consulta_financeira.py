from playwright.sync_api import expect

from pages.AcessoSite import AcessoSite
from pages.Login import Login
from pages.Cliente import Cliente
from pages.ConsultaFinanceira import ConsultaFinanceira
from data.DadosFinanceiro import CONSULTA_FINANCEIRA, MENSAGEM_LINHA_COPIADA


def test_consulta_financeira(page):
    acesso_site = AcessoSite(page)
    login = Login(page)
    cliente = Cliente(page, CONSULTA_FINANCEIRA["cliente"])
    consulta = ConsultaFinanceira(page)

    acesso_site.acesso_site()  # Acesso ao site
    login.logar_usuario()  # Realizar o login
    cliente.acesso_cliente()  # Acesso ao cliente

    consulta.acessar()  # Rotinas > Consulta Financeira
    consulta.copiar_linha_digitavel()

    expect(consulta.mensagem).to_be_visible()
    expect(consulta.mensagem).to_have_text(MENSAGEM_LINHA_COPIADA)

    consulta.confirmar_mensagem()  # Clica em OK
    expect(consulta.modal).to_have_count(0)  # A mensagem foi fechada
