import smtplib
from email.message import EmailMessage
from app.core.config import settings

def send_email(to_email:str,subject:str,body:str):
    message = EmailMessage()

    message["From"] = settings.MAIL_USERNAME
    message["To"] = to_email
    message["Subject"] = subject

    message.set_content(body)

    with smtplib.SMTP(settings.MAIL_SERVER,settings.MAIL_PORT) as server:
        server.starttls()

        server.login(
            settings.MAIL_USERNAME,
            settings.MAIL_PASSWORD
        )

        server.send_message(message)