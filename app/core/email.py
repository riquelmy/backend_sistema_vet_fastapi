from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from pathlib import Path
from app.core.config import settings

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    TEMPLATE_FOLDER=Path(__file__).parent.parent.parent / 'templates',
)

async def send_welcome_email(email_to: str, username: str):
    """
    Envia um e-mail de boas-vindas para um novo tutor.
    """
    template_body = {
        "username": username,
    }

    message = MessageSchema(
        subject="Bem-vindo ao VetCenter!",
        recipients=[email_to],
        template_body=template_body,
        subtype="html"
    )

    fm = FastMail(conf)
    await fm.send_message(message, template_name="welcome.html")