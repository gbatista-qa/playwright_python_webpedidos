# Automação de Testes E2E com Playwright e Python

Projeto de automação de testes end-to-end (E2E) do sistema **WebPedidos**, desenvolvido com **Python, Playwright e Pytest**.

O projeto utiliza o padrão **Page Object Model (POM)** para separar os testes da interação com as páginas, facilitando a manutenção, a reutilização e a evolução dos cenários.

## 🚀 Tecnologias utilizadas

* **Python** (testado com a versão 3.14)
* **Playwright**
* **Pytest** e **pytest-playwright**
* **pytest-html** — relatório da execução
* **Git/GitHub**

## 🧪 Cenários automatizados

| Teste | O que faz |
| --- | --- |
| `test_pedido_atacado.py` | Cria um pedido de atacado, da seleção do cliente ao fechamento |
| `test_pedido_laboratorio_multifocal.py` | Cria um pedido de laboratório com receita multifocal |
| `test_consulta_financeira.py` | Copia a linha digitável de um título e valida a mensagem exibida |
| `testes_negativos/test_login_senha_incorreta.py` | Valida a mensagem de erro e o bloqueio do acesso com senha errada |

> ⚠️ Os testes de pedido **enviam pedidos** no ambiente de QA configurado em `pages/AcessoSite.py`.

## 📁 Estrutura do projeto

```text
playwright_python/
│
├── automacao/
│   └── tests/
│       ├── test_consulta_financeira.py
│       ├── test_pedido_atacado.py
│       ├── test_pedido_laboratorio_multifocal.py
│       └── testes_negativos/
│           └── test_login_senha_incorreta.py
│
├── data/
│   ├── DadosFinanceiro.py
│   ├── DadosLogin.py
│   ├── DadosPedidos.py
│   └── ProdutosAtacado.py
│
├── pages/
│   ├── AcessoSite.py
│   ├── Cliente.py
│   ├── ConsultaFinanceira.py
│   ├── EscolhaEmpresa.py
│   ├── Login.py
│   ├── ReceitaLaboratorio.py
│   ├── SelecionaProdutosAtacados.py
│   └── TipoPedido.py
│
├── utils/
│   └── relatorio_email.py
│
├── .env.example
├── conftest.py
├── pytest.ini
└── requirements.txt
```

* **`automacao/tests/`** — os testes: descrevem **o que** está sendo validado.
* **`pages/`** — os Page Objects: concentram **como** interagir com cada tela.
* **`data/`** — os dados usados nos testes, como clientes, produtos e mensagens esperadas.
* **`utils/`** — o envio do relatório por e-mail.
* **`conftest.py`** — carrega o `.env` e adiciona a opção `--enviar-email`.
* **`pytest.ini`** — define a pasta dos testes e a raiz dos imports.

## 🧩 Page Object Model

O teste usa as classes de `pages/` e os dados de `data/`, sem depender dos detalhes dos elementos da tela:

```python
def test_consulta_financeira(page):
    acesso_site = AcessoSite(page)
    login = Login(page)
    cliente = Cliente(page, CONSULTA_FINANCEIRA["cliente"])

    acesso_site.acesso_site()
    login.logar_usuario()
    cliente.acesso_cliente()
```

Os locators e as ações ficam no Page Object:

```python
class EscolhaEmpresa:
    def __init__(self, page, empresa):
        self.page = page
        self.empresa = empresa

    def escolha_Empresa(self):
        self.page.locator(f"#empCodigo_{self.empresa}").click()
```

## ⚙️ Instalação

1. Clone o repositório e entre no diretório:

```bash
git clone https://github.com/gbatista-qa/playwright_python_webpedidos.git
cd playwright_python_webpedidos
```

2. Crie e ative o ambiente virtual.

No Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

No Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instale as dependências e os navegadores do Playwright:

```bash
pip install -r requirements.txt
playwright install
```

## 🔐 Configuração

Copie o arquivo `.env.example` para `.env` e preencha os valores:

| Variável | Uso |
| --- | --- |
| `WEBPEDIDOS_USUARIO` | Usuário de acesso ao sistema |
| `WEBPEDIDOS_SENHA` | Senha de acesso ao sistema |
| `SMTP_HOST` | Servidor de e-mail |
| `SMTP_PORTA` | Porta do servidor (padrão: 587) |
| `SMTP_USUARIO` | Conta que envia o relatório |
| `SMTP_SENHA` | Senha da conta de envio; no Gmail, uma senha de app |
| `EMAIL_DESTINATARIOS` | Destinatários, separados por vírgula |

As variáveis `SMTP_*` e `EMAIL_DESTINATARIOS` só são necessárias para o envio por e-mail. Variáveis já definidas no ambiente têm prioridade sobre o `.env`, que não é versionado.

## ▶️ Executando os testes

Todos os testes:

```bash
pytest
```

Um teste específico:

```bash
pytest automacao/tests/test_consulta_financeira.py
```

Com o navegador visível:

```bash
pytest --headed
```

Em outro navegador (`chromium`, `firefox` ou `webkit`):

```bash
pytest --browser=firefox
```

## 📧 Relatórios

Para gerar o relatório HTML:

```bash
pytest --html=reports/relatorio.html --self-contained-html
```

Para gerar o relatório e enviá-lo por e-mail:

```bash
pytest --enviar-email
```

O resumo e a lista de falhas vão no corpo do e-mail, com o relatório HTML em anexo. Se o envio falhar, um aviso aparece no terminal, sem alterar o resultado dos testes.

Para salvar capturas de tela das falhas em `test-results/`:

```bash
pytest --screenshot=only-on-failure
```

## 🔎 Debug dos testes

Com `--headed`, a chamada abaixo pausa a execução e abre o Playwright Inspector, para analisar a página e os locators:

```python
page.pause()
```

Os testes de pedido já terminam com `page.pause()`. Por isso, com `--headed`, eles aguardam o comando de continuar no Inspector.

## 📌 Boas práticas

* Priorizar locators semânticos, como `page.get_by_role("button", name="Entrar")`, e usar `page.locator("#id")` quando não houver alternativa.
* Manter as interações com a tela em `pages/` e os dados em `data/`.
* Nunca versionar credenciais: elas ficam somente no `.env`.

## 📈 Próximos passos

* [x] Implementar geração de relatórios HTML
* [x] Enviar o relatório por e-mail
* [ ] Incluir as capturas de tela das falhas no relatório
* [ ] Criar fixtures compartilhadas
* [ ] Implementar testes de API
* [ ] Executar os testes automaticamente com GitHub Actions
* [ ] Adicionar testes paralelos
* [ ] Melhorar tratamento de logs
* [ ] Aumentar cobertura dos fluxos críticos

## 👨‍💻 Autor

**Gustavo Batista**

Projeto desenvolvido para prática e evolução em **Quality Assurance (QA), automação de testes e desenvolvimento de software**, utilizando Python, Playwright e Pytest.
