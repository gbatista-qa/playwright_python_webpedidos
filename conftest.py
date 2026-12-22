import os
from pathlib import Path

from utils.relatorio_email import enviar_relatorio

ARQUIVO_ENV = Path(__file__).parent / ".env"

# Carrega o .env local; variáveis já definidas no ambiente têm prioridade
if ARQUIVO_ENV.exists():
    for linha in ARQUIVO_ENV.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha and not linha.startswith("#") and "=" in linha:
            chave, valor = linha.split("=", 1)
            os.environ.setdefault(chave.strip(), valor.strip())


def pytest_addoption(parser):
    parser.addoption(
        "--enviar-email",
        action="store_true",
        help="Envia o relatório da execução por e-mail",
    )


def pytest_configure(config):
    # O e-mail leva o relatório em anexo; gera um padrão se --html não foi informado
    if config.getoption("--enviar-email") and not config.getoption("htmlpath"):
        config.option.htmlpath = "reports/relatorio.html"
        config.option.self_contained_html = True


# Roda depois que o pytest-html grava o relatório
def pytest_terminal_summary(terminalreporter, config):
    if not config.getoption("--enviar-email"):
        return

    stats = terminalreporter.stats
    passou = len(stats.get("passed", []))
    pulou = len(stats.get("skipped", []))
    falhas = stats.get("failed", []) + stats.get("error", [])

    status = "FALHOU" if falhas else "OK" if passou else "SEM TESTES"
    corpo = f"Passou: {passou}\nFalhou/erro: {len(falhas)}\nPulado: {pulou}\n"
    if falhas:
        corpo += "\nFalhas:\n" + "\n".join(f"- {r.nodeid}" for r in falhas) + "\n"

    # Um problema no envio não pode mudar o resultado dos testes
    try:
        enviar_relatorio(f"[Testes E2E] {status}", corpo, config.getoption("htmlpath"))
        terminalreporter.write_line("Relatório enviado por e-mail.", green=True)
    except Exception as erro:
        terminalreporter.write_line(f"Falha ao enviar e-mail: {erro}", red=True)
