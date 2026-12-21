from pages.Login import Login
from pages.Cliente import Cliente
from pages.TipoPedido import TipoPedido
from pages.AcessoSite import AcessoSite
from pages.SelecionaProdutosAtacados import SelecionarProdutosAtacado
from pages.EscolhaEmpresa import EscolhaEmpresa
from data.ProdutosAtacado import PRODUTOS_ATACADO


def test_pedido_atacado(page):
    login = Login(page)
    acesso_site = AcessoSite(page)
    cliente = Cliente(page, "7")  # Declarando o cliente
    escolha_empresa = EscolhaEmpresa(page, "1")
    tipo_pedido = TipoPedido(page)
    selecionar = SelecionarProdutosAtacado(page)

    acesso_site.acesso_site()  # Acesso ao site

    login.logar_usuario()  # Realizar o login

    cliente.acesso_cliente()
    escolha_empresa.escolha_Empresa()

    tipo_pedido.selecionar_tipo("Atacado")  # Tipo de pedido "Atacado"

    # Pesquisa cada linha de produto e informa as lentes e suas quantidades
    for linha, lentes in PRODUTOS_ATACADO.items():
        selecionar.pesquisa_produtos_atacado(linha)
        selecionar.selecionar_lentes_atacado(lentes)

    selecionar.add_carrinho()  # Adiciona produtos ao carrinho e finaliza o pedido

    page.pause()
