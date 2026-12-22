from pytest_playwright.pytest_playwright import page
from pages.Login import Login
from pages.AcessoSite import AcessoSite
from pages.Cliente import Cliente
from pages.ReceitaLaboratorio import ReceitaLaboratorio
from pages.TipoPedido import TipoPedido
from pages.EscolhaEmpresa import EscolhaEmpresa
from data.DadosPedidos import PEDIDO_MULTIFOCAL

def test_pedido_laboratorio_multifocal(page):
    login = Login(page)
    tipo_pedido = TipoPedido(page)
    acesso_site = AcessoSite(page)
    cliente = Cliente(page, PEDIDO_MULTIFOCAL["cliente"])  # Declarando o cliente
    escolha_empresa = EscolhaEmpresa(page, PEDIDO_MULTIFOCAL["empresa"])

    acesso_site.acesso_site() #Acesso ao site

    login.logar_usuario() #Digitar o usuario, senha e dar OK


    cliente.acesso_cliente() #Acesso ao cliente
    escolha_empresa.escolha_Empresa()
    # #
    tipo_pedido.selecionar_tipo(PEDIDO_MULTIFOCAL["tipo_pedido"])
    #
    receita = ReceitaLaboratorio(page, **PEDIDO_MULTIFOCAL["receita"]) #Informar solicitante e Ordem de Compra
    receita.digitar_pedido()
    page.pause()

