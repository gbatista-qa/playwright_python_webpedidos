import os
from pathlib import Path

ARQUIVO_ENV = Path(__file__).parent / ".env"

# Carrega o .env local; variáveis já definidas no ambiente têm prioridade
if ARQUIVO_ENV.exists():
    for linha in ARQUIVO_ENV.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha and not linha.startswith("#") and "=" in linha:
            chave, valor = linha.split("=", 1)
            os.environ.setdefault(chave.strip(), valor.strip())
