from pages.Login import Login
from pages.Cliente import Cliente
from pages.TipoPedido import TipoPedido
from pages.AcessoSite import AcessoSite
from pages.SelecionaProdutosAtacados import SelecionarProdutosAtacado
from pages.EscolhaEmpresa import EscolhaEmpresa
from data.DadosPedidos import PEDIDO_ATACADO


def test_pedido_atacado(page):
    login = Login(page)
    acesso_site = AcessoSite(page)
    cliente = Cliente(page, PEDIDO_ATACADO["cliente"])  # Declarando o cliente
    escolha_empresa = EscolhaEmpresa(page, PEDIDO_ATACADO["empresa"])
    tipo_pedido = TipoPedido(page)
    selecionar = SelecionarProdutosAtacado(page)

    acesso_site.acesso_site()  # Acesso ao site

    login.logar_usuario()  # Realizar o login

    cliente.acesso_cliente()
    escolha_empresa.escolha_Empresa()

    tipo_pedido.selecionar_tipo(PEDIDO_ATACADO["tipo_pedido"])

    # Pesquisa cada linha de produto e informa as lentes e suas quantidades
    for linha, lentes in PEDIDO_ATACADO["produtos"].items():
        selecionar.pesquisa_produtos_atacado(linha)
        selecionar.selecionar_lentes_atacado(lentes)

    selecionar.add_carrinho(PEDIDO_ATACADO["contrato"])  # Adiciona produtos ao carrinho e finaliza o pedido

    page.pause()
