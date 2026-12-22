import os
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path


def enviar_relatorio(assunto, corpo, anexo=None):
    """Envia o resumo da execução por e-mail, com o relatório HTML em anexo."""
    obrigatorias = ("SMTP_HOST", "SMTP_USUARIO", "SMTP_SENHA", "EMAIL_DESTINATARIOS")
    faltando = [nome for nome in obrigatorias if not os.environ.get(nome)]
    if faltando:
        raise RuntimeError(f"preencha no .env: {', '.join(faltando)}")

    msg = EmailMessage()
    msg["Subject"] = assunto
    msg["From"] = os.environ["SMTP_USUARIO"]
    msg["To"] = os.environ["EMAIL_DESTINATARIOS"]
    msg.set_content(corpo)

    if anexo and Path(anexo).exists():
        msg.add_attachment(
            Path(anexo).read_bytes(),
            maintype="text",
            subtype="html",
            filename=Path(anexo).name,
        )

    porta = int(os.environ.get("SMTP_PORTA") or 587)
    with smtplib.SMTP(os.environ["SMTP_HOST"], porta, timeout=30) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        smtp.login(os.environ["SMTP_USUARIO"], os.environ["SMTP_SENHA"])
        smtp.send_message(msg)
