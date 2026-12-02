import os
import resend

from dotenv import load_dotenv

load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")

EMAIL_FROM = os.getenv("EMAIL_FROM")


def send_password_reset_email(email: str, token: str):
    frontend_url = os.getenv("FRONTEND_URL")

    reset_url = f"{frontend_url}/reset-password?token={token}"

    params = {
        "from": EMAIL_FROM,
        "to": [email],
        "subject": "Restablecer contraseña - Antony's",
        "html": f"""
            <h2>Restablecimiento de contraseña</h2>

            <p>Recibimos una solicitud para cambiar la contraseña
            de tu cuenta de Antony's.</p>

            <p>Para establecer una nueva contraseña, ingresá al siguiente enlace:</p>

            <a href="{reset_url}">
                Restablecer contraseña
            </a>

            <p>Este enlace vence en 30 minutos y solamente puede utilizarse una vez.</p>

            <p>Si no solicitaste este cambio, podés ignorar este correo.</p>
        """,
    }

    return resend.Emails.send(params)
