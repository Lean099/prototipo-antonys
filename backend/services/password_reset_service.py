import hashlib
import secrets
from sqlalchemy.orm import Session

from models.user_model import User
from models.password_reset_token_model import PasswordResetToken
from utils.hashPassword import hash_password

from datetime import datetime, timedelta, timezone


# Generar un token aleatorio seguro
def generate_reset_token():
    return secrets.token_urlsafe(32)


# Convertir el token en un hash SHA-256
def hash_reset_token(token: str):
    return hashlib.sha256(token.encode()).hexdigest()


# Calcular la fecha de vencimiento
def get_token_expiration():
    return datetime.now(timezone.utc) + timedelta(minutes=30)


def create_password_reset_token(db: Session, email: str):
    user = (
        db.query(User)
        .filter(
            User.email == email.lower().strip(),
            User.is_active == True,
            User.deleted_at.is_(None),
        )
        .first()
    )

    if not user:
        return None

    # Invalidar solicitudes anteriores del usuario
    db.query(PasswordResetToken).filter(
        PasswordResetToken.user_id == user.id, PasswordResetToken.used_at.is_(None)
    ).update({"used_at": datetime.now(timezone.utc)}, synchronize_session=False)

    # Generar nuevo token
    token = generate_reset_token()
    token_hash = hash_reset_token(token)

    reset_record = PasswordResetToken(
        user_id=user.id, token_hash=token_hash, expires_at=get_token_expiration()
    )

    db.add(reset_record)
    db.commit()

    return {"user": user, "token": token}


def reset_user_password(db: Session, token: str, new_password: str):
    token_hash = hash_reset_token(token)

    reset_record = (
        db.query(PasswordResetToken)
        .filter(
            PasswordResetToken.token_hash == token_hash,
            PasswordResetToken.used_at.is_(None),
        )
        .first()
    )

    if not reset_record:
        return False

    now = datetime.now(timezone.utc)
    expiration = reset_record.expires_at

    # SQLite puede devolver fechas sin información de zona horaria.
    if expiration.tzinfo is None:
        expiration = expiration.replace(tzinfo=timezone.utc)

    if expiration <= now:
        return False

    user = (
        db.query(User)
        .filter(
            User.id == reset_record.user_id,
            User.is_active == True,
            User.deleted_at.is_(None),
        )
        .first()
    )

    if not user:
        return False

    # Actualizar contraseña
    user.password = hash_password(new_password)

    # Marcar el token como utilizado
    reset_record.used_at = now

    db.commit()

    return True


def invalidate_password_reset_token(db: Session, token: str):
    token_hash = hash_reset_token(token)

    reset_record = (
        db.query(PasswordResetToken)
        .filter(
            PasswordResetToken.token_hash == token_hash,
            PasswordResetToken.used_at.is_(None),
        )
        .first()
    )

    if reset_record:
        reset_record.used_at = datetime.now(timezone.utc)
        db.commit()
