from pytest_playwright.pytest_playwright import page
from pages.Login import Login
from pages.AcessoSite import AcessoSite
from pages.Cliente import Cliente
from pages.ReceitaLaboratorio import ReceitaLaboratorio
from pages.TipoPedido import TipoPedido
from pages.EscolhaEmpresa import EscolhaEmpresa

def test_pedido_laboratorio_multifocal(page):
    login = Login(page)
    tipo_pedido = TipoPedido(page)
    acesso_site = AcessoSite(page)
    cliente = Cliente(page, 7)  # Declarando o cliente
    escolha_empresa = EscolhaEmpresa(page, "1")

    acesso_site.acesso_site() #Acesso ao site

    login.logar_usuario() #Digitar o usuario, senha e dar OK


    cliente.acesso_cliente() #Acesso ao cliente
    # escolha_empresa.escolha_Empresa()
    # #
    # tipo_pedido.selecionar_tipo("Laboratorio") #Tipo de pedido "Laboratorio"
    #
    # receita = ReceitaLaboratorio(page, "Teste Gustavo", "Teste11rgfe1", "TESTEQA") #Informar solicitante e Ordem de Compra
    # receita.digitar_pedido()
    page.pause()

